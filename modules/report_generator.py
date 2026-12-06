from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
def student_pdf(name,summary,history):
    out=BytesIO(); doc=SimpleDocTemplate(out,pagesize=A4); styles=getSampleStyleSheet()
    story=[Paragraph("TypeWise Student Performance Report",styles["Title"]),Spacer(1,12),
      Paragraph(f"Student: {name}",styles["Heading2"]),
      Paragraph(f"Tests: {summary['tests']} | Average WPM: {summary['avg_wpm']:.1f} | Best WPM: {summary['best_wpm']:.1f} | Accuracy: {summary['avg_accuracy']:.1f}%",styles["BodyText"]),Spacer(1,16)]
    data=[["Date","Language","Net WPM","Accuracy"]]
    for r in history[:30]: data.append([str(r.get("completed_at",""))[:16],r.get("language",""),r.get("net_wpm",""),r.get("accuracy","")])
    t=Table(data,repeatRows=1); t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#253b78")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("GRID",(0,0),(-1,-1),.4,colors.lightgrey),("PADDING",(0,0),(-1,-1),6)]))
    story.append(t); doc.build(story); return out.getvalue()
