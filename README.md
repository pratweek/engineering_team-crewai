# EngineeringTeam (CrewAI Multi-Agent Workflow)

**EngineeringTeam** is a multi-agent software engineering pipeline built with **CrewAI** (`@CrewBase`) that coordinates architecture design, backend implementation, Gradio frontend generation, and unit testing. You pass any high-level system `requirements` in `main.py` (customizable per project), and the crew writes the resulting backend module, runnable Gradio UI (`app.py`), validation script, and `unittest` suite directly into the `sandbox/` directory.

---

## **Overview & Default Use Case**

* **Customizable Requirements (`main.py`)**: Edit the `requirements` string before running to target any system.
* **Included Sample Spec**: By default, `main.py` defines a trading simulation account management system supporting account creation, deposits/withdrawals (with overdraft and balance guards), share buy/sell tracking, portfolio valuation, profit/loss reporting, transaction history, and a `get_share_price(symbol)` helper with fixed test prices for `AAPL`, `TSLA`, and `GOOGL`.
* **MCP Compatibility Patch**: Imports `engineering_team.patch` on startup to apply the CrewAI MCP monkey-patch before initializing the crew.
* **Runnable Output (`sandbox/`)**: Generated files sit flat in `sandbox/` (no nested packages), so running `app.py` launches the project UI.

---

## **Architecture & Agents**

* **Sequential Pipeline (`Process.sequential`)**: Executes tasks in order with `verbose=True`, `tracing=True`, and `gemini/gemini-3.1-flash-lite` as the crew orchestration/fallback LLM.
* **Engineering Lead (`design_task`)**: Uses `openrouter/openrouter/free` (`temperature=0.2`) with **Context7 MCP** (`https://mcp.context7.com/mcp`) to design modules, function signatures, and Gradio 6 API guidance without writing code.
* **Backend Engineer (`code_task`)**: Uses `openrouter/recursive/flint-v1.1:free` (`temperature=0.2`) with `sandbox_tools` to build Python standard-library-only backend modules (no UI code).
* **Frontend Engineer (`frontend_task`)**: Uses `gemini/gemini-3.1-flash-lite` with `sandbox_tools` and **Context7 MCP** to create a single-file Gradio 6 UI (`app.py`) styled with `#ecad0a`, `#209dd7`, `#753991`, and grays for light and dark mode, plus a `_validate.py` construction check.
* **Test Engineer (`test_task`)**: Uses `gemini/gemini-3.1-flash-lite` with `sandbox_tools` to write, run, and fix `unittest`-based backend tests until they pass.

---

## **Sandboxed Execution (`sandbox_tools`)**

* **`reset_sandbox()`**: Called at the start of `run()` to wipe and re-initialize `sandbox/` as a fresh Python 3.13 `uv` project with `gradio` installed.
* **Workspace File Tools**: `list_sandbox_files`, `read_sandbox_file`, and `write_sandbox_file` for inspecting and writing generated files.
* **Ephemeral Docker Runner (`run_sandbox_python`)**: Executes scripts via `uv run` inside `ghcr.io/astral-sh/uv:python3.13-bookworm-slim` with `sandbox/` mounted at `/workspace` (`--rm`, 300-second timeout).
* **Cache Bypass**: `_never_cache` disables CrewAI tool caching (`cache_function` returns `False`) so agents always read current sandbox state.

---

## **Entry Points & Commands**

* **`run()`**: Resets `sandbox/` and executes `EngineeringTeam().crew().kickoff(inputs={'requirements': requirements})`.
* **Additional CrewAI Hooks**: `train()`, `test()`, `replay()`, and `run_with_trigger()` are exposed in `main.py` for iterative tuning and payload-driven runs.
* **Launch Generated App**: After the crew finishes, enter `sandbox/` and run `uv run app.py` (or `python app.py` in the initialized environment) to open the UI.

---

## **Environment & Prerequisites**

* **Environment Variables**: `GEMINI_API_KEY` and `OPENROUTER_API_KEY` (configured via `.env` / `python-dotenv`).
* **Host Requirements**: Docker Desktop, `uv`, and Python 3.13.
* **Sandbox Dependency Rule**: Standard library only for backend and `unittest` modules; `gradio` is the only third-party package in the sandbox.
