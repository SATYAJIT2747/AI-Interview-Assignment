import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

fig, ax = plt.subplots(figsize=(10, 5.2))
ax.set_xlim(0, 100); ax.set_ylim(0, 60); ax.axis("off")

def box(x, y, w, h, text, fc="#ffffff"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4", ec="black", fc=fc, lw=1))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=9)

def arrow(x1, y1, x2, y2, label=""):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="->", lw=1))
    if label:
        ax.text((x1 + x2) / 2, (y1 + y2) / 2 + 1.2, label, ha="center", fontsize=7.5, style="italic")

box(1, 44, 13, 8, "User\n(web / app)", "#eef3fb")
box(20, 44, 15, 8, "API / Backend\n(FastAPI)")
box(41, 44, 16, 8, "Input guardrails\n(PII, injection)")
box(63, 44, 16, 8, "Orchestrator\n(prompt + memory)", "#fff4e6")
box(84, 44, 14, 8, "LLM\n(API or self-hosted)", "#fff4e6")

box(52, 24, 18, 9, "Retriever\n(embed query +\nvector search)")
box(72, 24, 13, 9, "Tools / APIs\n(DB, search,\ncalculator)")
box(29, 24, 17, 9, "Memory store\n(chat history,\nuser profile)")

box(52, 4, 18, 9, "Vector DB\n(chunks + embeddings)", "#eef7ee")
box(25, 4, 20, 9, "Ingestion pipeline\n(load, chunk, embed)", "#eef7ee")
box(81, 4, 17, 9, "Output guardrails\n+ logging / eval")

arrow(14, 48, 20, 48, "message")
arrow(35, 48, 41, 48)
arrow(57, 48, 63, 48)
arrow(79, 49.5, 84, 49.5, "prompt")
arrow(84, 46.5, 79, 46.5)
arrow(68, 44, 62, 33.5, "query")
arrow(75, 44, 78, 33.5, "tool call")
arrow(64, 44, 40, 33.5, "history")
arrow(61, 24, 61, 13.5)
arrow(45, 8.5, 52, 8.5, "index")
arrow(94, 44, 92, 13.5, "answer")
plt.tight_layout()
plt.savefig("figures/chatbot_architecture.png", dpi=160)
