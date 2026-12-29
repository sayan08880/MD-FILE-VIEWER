"""Local AI through Ollama: connect, pick models, status, and RAG chat."""
import glob, json, os, shutil, subprocess, time
from pathlib import Path

from PySide6.QtCore import QByteArray, QUrl
from PySide6.QtNetwork import QNetworkAccessManager, QNetworkProxy, QNetworkReply, QNetworkRequest

import rag

URL = "http://127.0.0.1:11434/api/"
STATE = Path.home() / ".config/mdviewer/ai.json"
GB = 1024 ** 3


def read_number(*paths):
    for path in paths:
        try:
            return int(Path(path).read_text())
        except (OSError, ValueError):
            pass
    return None


def intel_gpu():
    """Intel has no busy-percent file: estimate it from the time the GPU is not asleep."""
    lines = []
    for card in glob.glob("/sys/class/drm/card[0-9]"):
        try:
            if Path(card, "device/vendor").read_text().strip() != "0x8086":
                continue
        except OSError:
            continue
        idle = [f"{card}/gt/gt0/rc6_residency_ms", f"{card}/power/rc6_residency_ms",
                f"{card}/device/tile0/gt0/gtidle/idle_residency_ms"]  # last one: xe driver
        before, start = read_number(*idle), time.monotonic()
        time.sleep(0.25)
        after, passed = read_number(*idle), (time.monotonic() - start) * 1000
        text = "Intel graphics (uses shared RAM)"
        if before is not None and after is not None:
            text += f": about {max(0, min(100, 100 - (after - before) / passed * 100)):.0f}% busy"
        now = read_number(f"{card}/gt_act_freq_mhz", f"{card}/device/tile0/gt0/freq0/act_freq")
        top = read_number(f"{card}/gt_max_freq_mhz", f"{card}/device/tile0/gt0/freq0/max_freq")
        if now is not None and top:
            text += f", {now} / {top} MHz"
        lines.append(text)
    return lines


def system_usage():
    lines = []
    try:
        mem = {l.split(":")[0]: int(l.split()[1]) * 1024 for l in open("/proc/meminfo")}
        lines.append(f"- RAM: {(mem['MemTotal'] - mem['MemAvailable']) / GB:.1f} / {mem['MemTotal'] / GB:.1f} GB used")
        lines.append(f"- CPU load (1 min): {min(100, os.getloadavg()[0] / os.cpu_count() * 100):.0f}%")
    except (OSError, KeyError, ValueError):
        lines.append("- RAM / CPU: not available")
    gpu = []
    if shutil.which("nvidia-smi"):
        try:
            out = subprocess.run(["nvidia-smi", "--query-gpu=name,utilization.gpu,memory.used,memory.total",
                                  "--format=csv,noheader"], capture_output=True, text=True, timeout=3)
            if out.returncode == 0:
                gpu = out.stdout.strip().splitlines()
        except (OSError, subprocess.SubprocessError):
            pass
    for path in [] if gpu else glob.glob("/sys/class/drm/card*/device/gpu_busy_percent"):
        try:
            gpu.append(Path(path).read_text().strip() + "% busy")
        except OSError:
            pass
    gpu += intel_gpu()
    return "\n".join(lines + [f"- GPU: {g}" for g in gpu or ["usage not available"]])


class LocalAI:
    """Mixed into ChatPanel."""

    def local_init(self):
        self.local_net = QNetworkAccessManager(self)
        self.local_net.setProxy(QNetworkProxy(QNetworkProxy.NoProxy))
        try:
            state = json.loads(STATE.read_text())
            self.mode, self.local_models = state["mode"], list(state["models"])
        except (OSError, ValueError, KeyError, TypeError):
            self.mode, self.local_models = "ca", []
        self.local_index = (None, None)

    def use_mode(self, mode):
        self.cancel()
        self.mode = mode
        try:
            STATE.parent.mkdir(parents=True, exist_ok=True)
            STATE.write_text(json.dumps({"mode": mode, "models": self.local_models}))
        except OSError:
            pass  # the choice then lasts until the app closes
        self.update_title()

    def ollama(self, endpoint, body, done, chunk=None):
        request = QNetworkRequest(QUrl(URL + endpoint))
        request.setTransferTimeout(300000 if body else 4000)  # models can load slowly
        if body is None:
            reply = self.local_net.get(request)
        else:
            request.setHeader(QNetworkRequest.ContentTypeHeader, "application/json")
            reply = self.local_net.post(request, QByteArray(json.dumps(body).encode()))
        if chunk:
            reply.readyRead.connect(lambda: reply.attribute(
                QNetworkRequest.HttpStatusCodeAttribute) == 200 and chunk(bytes(reply.readAll())))

        def finished():
            ok = reply.error() == QNetworkReply.NoError
            data = bytes(reply.readAll())
            error = "" if ok else reply.errorString()
            try:
                value = json.loads(data) if data and not chunk else {}
                error = error and json.loads(data).get("error", error)
            except (ValueError, AttributeError):
                value = {}
            reply.deleteLater()
            done(ok, value, error, data)

        reply.finished.connect(finished)
        return reply

    def with_models(self, done):
        """done(chat models, embedding models), or a help message if Ollama is down."""
        def got(ok, value, error, data):
            if not ok:
                self.say("AI", f"**Ollama not connected:** {error}\n\nStart it with `ollama serve`, "
                               "then type **/connectla**. See **/help**.")
                return
            names = [m["name"] for m in value.get("models", [])]
            done([n for n in names if "embed" not in n], [n for n in names if "embed" in n])
        self.ollama("tags", None, got)

    def model_list(self, models):
        return "\n".join(f"- `{m}`" + (" ✓ selected" if m in self.local_models else "") for m in models)

    def connect_local(self, wanted=""):
        def done(models, _):
            if not models:
                self.say("AI", "Ollama is running but has no chat model. Run `ollama pull llama3.2`.")
                return
            chosen = []
            for name in wanted.replace(",", " ").split():
                match = next((m for m in models if m in (name, name + ":latest")), None)
                if not match:
                    self.say("AI", f"No model named `{name}`.\n\n{self.model_list(models)}")
                    return
                chosen.append(match)
            self.local_models = (chosen or [m for m in self.local_models if m in models]
                                 or (models if len(models) == 1 else []))
            self.use_mode("la")
            if self.local_models:
                self.say("AI", "**Local AI connected:** " + ", ".join(self.local_models))
            else:
                self.say("AI", f"Choose with **/la name** (or several names):\n\n{self.model_list(models)}")
        self.with_models(done)

    def show_local_models(self):
        self.with_models(lambda chat, embed: self.say("AI",
            f"**Chat models**\n\n{self.model_list(chat) or '- none'}\n\n"
            f"**Embedding (RAG) models:** {', '.join(embed) or 'none (keyword search is used)'}"))

    def show_local_status(self):
        def got(ok, value, error, data):
            running = "\n".join(f"- Loaded: `{m['name']}` — {m.get('size', 0) / GB:.1f} GB, "
                                f"{m.get('size_vram', 0) / GB:.1f} GB on GPU" for m in value.get("models", []))
            self.say("AI", f"**Ollama:** {'Connected ✓' if ok else 'Disconnected ✗'}\n\n"
                           f"**Selected:** {', '.join(self.local_models) or 'none'}\n\n"
                           f"{running or '- No model loaded in memory'}\n{system_usage()}")
        self.ollama("ps", None, got)

    # ---- question -> retrieval -> one answer per selected model ----
    def ask_local(self, question, text):
        turn, models = self.turn, list(self.local_models)

        def answer(excerpts):
            if turn == self.turn:
                self.local_generate(question, excerpts, models)

        if len(text) <= rag.FULL_DOC_LIMIT:
            answer([text])
            return
        chunks = rag.chunk_markdown(text)

        def with_embedder(_, embedders):
            if turn != self.turn:
                return
            if not embedders:
                answer(rag.retrieve(chunks, question, k=5))
                return
            key = (text, embedders[0])
            cached = self.local_index[1] if self.local_index[0] == key else None

            def got(ok, value, error, data):
                if turn != self.turn:
                    return
                vectors = value.get("embeddings") or []
                if cached:
                    docs, query = cached, vectors[0] if vectors else None
                else:
                    docs, query = vectors[:-1], vectors[-1] if vectors else None
                    if docs:
                        self.local_index = (key, docs)
                answer(rag.retrieve(chunks, question, docs, query, k=5))

            self.reply = self.ollama("embed", {"model": embedders[0],
                                               "input": ([] if cached else chunks) + [question]}, got)
        self.with_models_quiet(with_embedder)

    def with_models_quiet(self, done):
        def got(ok, value, error, data):
            done([], [m["name"] for m in value.get("models", []) if "embed" in m["name"]])
        self.reply = self.ollama("tags", None, got)

    def local_generate(self, question, excerpts, models):
        turn, name = self.turn, models[0]
        context = "\n\n---\n\n".join(excerpts)
        history = [{"role": "assistant" if h["role"] == "model" else "user",
                    "content": h["parts"][0]["text"]} for h in self.history[-6:]]
        body = {"model": name, "options": {"num_ctx": 8192}, "messages":
                [{"role": "system", "content": self.system_prompt}] + history +
                [{"role": "user", "content": f"<document_excerpts>\n{context}\n</document_excerpts>\n\n"
                                             f"Question: {question}"}]}
        pending, parts, errors = bytearray(), [], []

        def feed(data, last=False):
            if turn != self.turn:
                return
            pending.extend(data + (b"\n" if last else b""))
            *lines, rest = bytes(pending).split(b"\n")
            pending[:] = rest
            for line in filter(bytes.strip, lines):
                try:
                    event = json.loads(line)
                    if event.get("error"):
                        errors.append(event["error"])
                    parts.append(event.get("message", {}).get("content", ""))
                except (ValueError, AttributeError):
                    pass
            self.partial = "".join(parts)
            if self.live and self.partial:
                self.live.set_text(self.partial)

        def received(ok, value, error, data):
            if turn != self.turn:
                return
            feed(data if ok else b"", last=True)
            text = "".join(parts).strip()
            problem = errors[0] if errors else error
            label = f"`{name}`\n\n" if len(self.local_models) > 1 else ""
            if text and not problem and name == self.local_models[0]:
                self.history += [{"role": "user", "parts": [{"text": question}]},
                                 {"role": "model", "parts": [{"text": text}]}]
            shown = text + (f"\n\n*Error: {problem}*" if problem else "")
            self.partial = ""
            if len(models) == 1:
                self.set_busy(False)
            self.say("AI", label + (shown or "The model returned no answer."))
            if len(models) > 1:
                self.local_generate(question, excerpts, models[1:])

        self.reply = self.ollama("chat", body, received, feed)
