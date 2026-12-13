"""Optional, version-specific PDF renderer. Run from the root with ReportLab 4."""
from pathlib import Path
import sys

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase.pdfmetrics import stringWidth

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples" / "recovery"))
from model import load_inputs, scenarios  # noqa: E402
sys.path.insert(0, str(ROOT / "examples" / "handover"))
from reconcile import load_case, reconcile, report  # noqa: E402


def render():
    data = load_inputs()
    values = [pair for _, pair in scenarios(data)]
    if values != [(270, -30), (270, -30), (210, 30), (240, 0), (255, -15)] or any(
        data[k] != v for k, v in dict(identity_ready=90, backup_ready=60, work_orders_restore=90,
                                     drawings_restore=60, dispatch_validation=30, rpo=30,
                                     maximum_tolerable_disruption=480, rto=240).items()
    ):
        raise ValueError("Review the narrative and chart before exporting changed assumptions")
    output = ROOT / "output" / "pdf" / "dispatch-decision.pdf"
    output.parent.mkdir(exist_ok=True, parents=True)
    w, h = A4
    c = canvas.Canvas(str(output), pagesize=A4, invariant=1)
    c.setTitle("Dispatch recovery | A staffing decision")
    c.setAuthor("Cybersecurity Risk & Assurance | Fictional case study")
    c.setSubject("Illustrative staffing alternatives for a four-hour dispatch objective")
    ink, muted, teal, rust = "#142F40", "#445968", "#006958", "#A33C20"
    line, paper, sky, gray = "#CCD7D8", "#EFF6F3", "#375E7B", "#DAE5E9"
    left, right = 42, w - 42
    body, bold = "Helvetica", "Helvetica-Bold"

    def label(x, y, msg, size=10, font=body, color=ink, align="left", maxw=None):
        width = stringWidth(msg, font, size)
        if maxw and width > maxw:
            raise ValueError((msg, width, maxw))
        start = x - {"left": 0, "right": width, "center": width / 2}[align]
        if start < left-1 or start+width > right+1:
            raise ValueError((msg, start, width))
        c.setFillColor(HexColor(color))
        c.setFont(font, size)
        c.drawString(start, h - y, msg)

    def box(x, y, width, height, color):
        c.setFillColor(HexColor(color))
        c.rect(x, h - y - height, width, height, fill=1, stroke=0)

    def rule(y, color=line):
        box(left, y, right-left, 0.65, color)

    box(left, 33, 15, 11, teal)
    label(65, 42, "OPERATIONS    /    DECISION BRIEF", 9.2, bold)
    label(right, 42, "FICTIONAL CASE     /     DISPATCH", 9, bold, muted, "right")
    rule(55, ink)
    label(left, 95, "Dispatch would miss the four-hour", 32.5, "Times-Roman")
    label(left, 130, "target by 30 minutes", 32.5, "Times-Roman")
    label(left, 157, "A dispatcher needs both a work order and the current engineering drawing. One specialist", 11.4)
    label(left, 173, "is scheduled to restore both. Each task fits on its own, but the combined schedule runs late.", 11.4)

    box(left, 194, right-left, 78, paper)
    box(left, 194, 3, 78, teal)
    label(57, 213, "DECISION REQUESTED     /     OPERATIONS DIRECTOR", 8.6, bold, teal)
    label(57, 235, "Reserve one extra specialist for a 60-minute drawing restore during a timed rehearsal.", 11.2, bold)
    label(57, 253, "Confirm the two jobs can run together before making a permanent staffing commitment.", 10.9)

    label(left, 308, "Where the time goes", 19, "Times-Bold")
    label(right, 308, "MODELED MINUTES FROM DISRUPTION", 8.3, bold, muted, "right")
    rule(320)
    x0, scale = 164, 1.347
    def x(m):
        return x0 + m * scale

    def bar(start, end, y, color, msg, fg="#FFFFFF", thick=22):
        box(x(start)+0.6, y, (end-start)*scale-1.2, thick, color)
        label((x(start)+x(end))/2, y+thick/2+3, msg, 8.6, bold, fg, "center",
              (end-start)*scale-4)

    for m in (0, 60, 90, 120, 180, 240, 270):
        color = rust if m == 240 else muted
        label(x(m), 342, "240 target" if m == 240 else str(m), 8.4, bold, color, "center")
        if m != 240:
            box(x(m), 349, 0.45, 148, line)
    label(left, 365, "Prerequisites", 10, bold)
    label(left, 381, "Run together", 9.4, body, muted)
    bar(0, 90, 350, gray, "Identity  90", ink, 18)
    bar(0, 60, 370, gray, "Backup  60", ink, 18)
    box(x(90)+5, 361, 146, 16, "#FFFFFF")
    label(x(90)+9, 373, "Both restores wait for identity.", 9.5, body, muted)
    label(left, 413, "One specialist", 10, bold)
    label(left, 428, "4 h 30 min   /   late", 9.4, bold, rust)
    bar(90, 180, 404, sky, "Orders  90")
    bar(180, 240, 404, teal, "Drawing  60")
    bar(240, 270, 404, rust, "Verify")
    label(left, 464, "Two specialists", 10, bold)
    label(left, 479, "3 h 30 min   /   early", 9.4, bold, teal)
    bar(90, 180, 447, sky, "Orders  90")
    bar(90, 150, 471, teal, "Drawing  60")
    bar(180, 210, 447, ink, "Verify")
    label(x(225), 461, "Spare", 8.3, bold, teal, "center")
    box(x(240)-0.5, 349, 1, 148, rust)
    label(left, 518, "Verification takes 30 minutes. The clock stops when the coordinator checks the drawing revision,", 10.2)
    label(left, 532, "assigns a work order and retrieves the saved assignment.", 10.2)
    rule(550)
    label(left, 578, "What the director should check", 18.5, "Times-Bold")
    sections = [
        ("Earlier backup", "Moving backup readiness from minute 60 to minute 30 saves no time.",
         "Identity remains the slower prerequisite at minute 90."),
        ("A delayed start", "If identity takes 120 minutes, parallel work finishes exactly on target.",
         "At 135 minutes, dispatch is 15 minutes late even with two specialists."),
        ("Inconsistent data", "A quick restore can still lose assignments. Check both recovered records",
         "against the 30-minute loss limit and reconcile the drawing revision.")
    ]
    for i, (title, first, second) in enumerate(sections):
        y = 603 + 44*i
        label(left, y, title, 10.2, bold, ink)
        label(164, y, first, 10.4, maxw=right-164)
        label(164, y+14, second, 10.4, maxw=right-164)
    rule(726, ink)
    label(left, 747, "NEXT REVIEW", 8.8, bold, teal)
    label(132, 747, "Within five working days of approval, the continuity lead should confirm staffing,", 10.4)
    label(132, 762, "check for shared resource limits and set a rehearsal date with the dispatch lead.", 10.4)
    rule(784)
    label(left, 803, "DEMO-DISPATCH    /    Assumptions only. No observed recovery or approved service commitment.", 8.6, bold, muted)
    label(left, 817, "Source within this project    /    examples/recovery/assumptions.json and model.py", 8.6, body, muted)
    label(right, 817, "01   /   01", 8.6, bold, muted, "right")
    c.showPage()
    c.save()

    scope, tables = load_case()
    results = (ROOT / "examples/handover/results.md").read_text(encoding="utf-8")
    if report(scope, tables) != results:
        raise ValueError("Reconcile the published handover rows before rendering")
    snapshots = [reconcile(scope, tables, date) for date in scope["reviews"]]
    if ([[row["result"] for row in s["rows"]] for s in snapshots] != [
            ["On time"]*5 + ["Late", "Unknown", "Unknown"],
            ["On time"]*5 + ["Late", "On time", "Unknown"]]
            or any((s["due"], s["covered"], s["tickets"], s["closed"]) != (8, 7, 8, 8)
                   for s in snapshots)
            or snapshots[0]["rows"][5]["at"] != "2026-10-31T18:42:00+03:00"):
        raise ValueError("Update the handover narrative before rendering changed results")

    c = canvas.Canvas(str(output.with_name("handover-decision.pdf")), pagesize=A4, invariant=1)
    c.setTitle("Contract handover | Decision on supplier assurance")
    c.setAuthor("Cybersecurity Risk & Assurance | Fictional case study")
    box(left, 33, 15, 11, teal)
    label(65, 42, "SUPPLIER ASSURANCE    /    DECISION BRIEF", 9.2, bold)
    label(right, 42, "01 NOV 2026    /    09:00 UTC+03", 9, bold, muted, "right")
    rule(55, ink)
    label(left, 95, "Eight tickets closed. Can we sign off", 31, "Times-Roman")
    label(left, 129, "on the contractor handover?", 31, "Times-Roman")
    label(left, 156, "A supplier handed over the West maintenance contract. The owner needs to know whether", 11.4)
    label(left, 172, "the service recorded each assignment removal by 18:00 on 31 October.", 11.4)
    box(left, 192, right-left, 78, paper)
    box(left, 192, 3, 78, teal)
    label(57, 211, "RECOMMENDATION     /     CONTRACT OWNER", 8.6, bold, teal)
    label(57, 233, "Hold sign-off on the access report. One removal was late and one remains unconfirmed.", 10.9, bold)
    label(57, 252, "Check remaining West permissions separately. East approval covers only its own work.", 10.8)
    label(left, 303, "What the records support", 19, "Times-Bold")
    label(right, 303, "8 ASSIGNMENTS DUE    /    UTC+03", 8.5, bold, muted, "right")
    rule(316)
    for i, row in enumerate(snapshots[0]["rows"]):
        label(159+51*i, 337, row["id"], 9.7, bold, muted, "center")
    colors = {"On time": (teal, "#FFFFFF"), "Late": (rust, "#FFFFFF"), "Unknown": (gray, ink)}
    for (date, snap, y) in zip(["31 Oct   20:00", "01 Nov   09:00"], snapshots, [345, 375]):
        label(left,y+16,date,10.5,bold)
        for i, row in enumerate(snap["rows"]):
            bg, fg = colors[row["result"]]
            box(134.5+51*i, y, 49, 25, bg)
            label(159+51*i,y+16,row["result"],9.2,bold,fg,"center",47)
    label(left, 424, "Six removal events were on time. A07 was confirmed at 20:34 for an event at 17:57.", 10.8)
    label(left, 440, "The records establish event timing. They leave effective permissions and actual use unresolved.", 10.8)
    rule(461)
    label(left, 491, "Why the supplier total is misleading", 18.5, "Times-Bold")
    notes = [
        ("Coverage", "Two closed tickets refer to A03. No ticket refers to A08. Eight tickets",
         "therefore cover seven of the eight assignments due to end."),
        ("Timing", "The supplier closed A06 at 17:58. The service owner recorded removal",
         "at 18:42, 42 minutes late. The record does not show whether access was used."),
        ("Scope", "The roster contained ten assignments. A09 had an approved extension.",
         "A10 belonged to East, even though its worker also held A06 in West.")
    ]
    for i, (heading, first, second) in enumerate(notes):
        y = 516 + i*44
        label(left, y, heading, 10.5, bold)
        label(147, y, first, 10.5, maxw=right-147)
        label(147, y+15, second, 10.5, maxw=right-147)
    rule(641, ink)
    label(left, 669, "Decisions and owners", 17.8, "Times-Bold")
    label(left, 693, "01 Nov, noon", 10.3, bold, teal)
    label(147, 693, "The contract administrator should reconcile A03 and request the missing A08", 10.4)
    label(147, 708, "record. Escalate if the owner cannot confirm when the assignment ended.", 10.4)
    label(left, 735, "02 Nov, noon", 10.3, bold, teal)
    label(147, 735, "The identity lead should explain A06 and compare effective permissions", 10.4)
    label(147, 750, "with each approved package. Preserve separately authorized East work.", 10.4)
    rule(784)
    label(left, 803, "DEMO-HANDOVER    /    Fictional records and deadlines. No verified remediation or client engagement.", 8.6, bold, muted)
    label(left, 817, "Source within this project    /    examples/handover/results.md and the three supporting registers", 8.6, body, muted)
    label(right, 817, "01   /   01", 8.6, bold, muted, "right")
    c.showPage()
    c.save()


if __name__ == "__main__":
    render()
