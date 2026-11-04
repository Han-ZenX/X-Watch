from pathlib import Path
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,PageBreak,Table,TableStyle,Flowable
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.lib.colors import HexColor,white
from reportlab.lib.enums import TA_LEFT
root=Path(r'G:/C++/X-Watch-master')
pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'))
navy=HexColor('#173f50');teal=HexColor('#137c87');gray=HexColor('#51616a')
styles={
 'title':ParagraphStyle('title',fontName='STSong-Light',fontSize=25,leading=34,textColor=navy,spaceAfter=13),
 'sub':ParagraphStyle('sub',fontName='STSong-Light',fontSize=11,leading=17,textColor=gray,spaceAfter=18),
 'h':ParagraphStyle('h',fontName='STSong-Light',fontSize=15,leading=22,textColor=teal,spaceBefore=15,spaceAfter=8),
 'b':ParagraphStyle('b',fontName='STSong-Light',fontSize=11,leading=19,textColor=navy,spaceAfter=10),
 'small':ParagraphStyle('small',fontName='STSong-Light',fontSize=9,leading=15,textColor=gray,spaceAfter=8)}
story=[]
def P(s,kind='b'):story.append(Paragraph(s,styles[kind]))
def H(s):P(s,'h')
def box(s):
 t=Table([[Paragraph(s,styles['b'])]],colWidths=[483]);t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),HexColor('#eaf3f4')),('BOX',(0,0),(-1,-1),.5,HexColor('#bed7da')),('LEFTPADDING',(0,0),(-1,-1),12),('RIGHTPADDING',(0,0),(-1,-1),12),('TOPPADDING',(0,0),(-1,-1),11),('BOTTOMPADDING',(0,0),(-1,-1),4)]));story.append(t)
P('佳明 EXO 表圈天线技术','title')
P('官方公开介绍与相关专利解读<br/>整理日期：2026-11-04 ｜ 适用范围：技术理解与 Fenix 7S 结构分析','sub')
box('核心认识：EXO 将天线与手表前部金属结构结合，让金属表圈参与射频设计。官方产品介绍证明这种设计存在；它并没有公开 Fenix 7S 的完整天线图纸或触点定义。')
H('1. 佳明官方公开说了什么')
P('佳明产品经理 Jon Hosler 在 2022 年的 fēnix 十周年回顾中，将 EXO 天线列为 fēnix 3 的重要升级：传统金属前壳可能妨碍内部天线接收，EXO 使金属外观与接收功能能够结合。文章称 GPS 定位获取时间有所缩短，但没有给出该段改进的量化测试条件或数值。[1]')
P('佳明 fēnix 3 官方产品页明确标注不锈钢 EXO 天线，并列出 GPS、GLONASS 支持。[2] 这构成了“金属结构可承担天线功能”的产品证据；其具体内部实现仍应结合结构资料理解。')
H('2. 这些介绍的证据边界')
P('可以确认的是 fēnix 3 的公开产品特性和 EXO 的设计动机。不能据此推出所有代际都采用同一导体形状、同一馈点位置，或认定 Fenix 7S 的蓝牙与 GNSS 共用表圈。')
P('更快获取定位与更高位置精度也应分开理解：上述回顾明确提到定位获取速度，并没有单独给出 EXO 对定位误差的提升幅度。')
P('资料性质：本文件为依据公开来源整理的中文说明，非佳明官方发布文件。文中编号对应第 3 页的可点击来源。','small')
story.append(PageBreak())
P('表圈如何参与接收','title')
P('依据佳明相关专利理解结构；以下图示为原理简化图。','sub')
H('3. 相关专利提供的实现思路')
P('佳明名下的 US20140225786A1《Watch with bezel antenna configuration》公开于 2014-08-14。摘要与说明书描述：在壳体上侧、显示屏周缘布置第一天线，可将其与表圈集成，并通过电容耦合与壳内导电部件／第二天线协同接收定位信号。[3]')
P('该文件还描述了直接导体连接、馈电和接地连接等实施变体，也讨论了定位与通信天线的组合。专利覆盖多种方案，不意味着它们全部出现在同一款量产表内；该文件也未被本次来源明确确认为每代 EXO 产品的唯一对应专利。[3]')
class Diagram(Flowable):
 def __init__(self):Flowable.__init__(self);self.width=483;self.height=215
 def draw(self):
  c=self.canv
  def t(x,y,s,size=10):c.setFont('STSong-Light',size);c.setFillColor(navy);c.drawString(x,y,s)
  c.setFillColor(HexColor('#f2f6f7'));c.roundRect(0,0,483,210,8,fill=1,stroke=0)
  t(16,188,'电容耦合方案示意（非实物截面、非按比例）',11)
  c.setFillColor(HexColor('#e3b969'));c.rect(23,137,155,15,fill=1,stroke=0);c.rect(305,137,155,15,fill=1,stroke=0)
  t(172,161,'显示屏所在区域')
  c.setFillColor(HexColor('#d0dce4'));c.rect(187,131,110,18,fill=1,stroke=0)
  c.setFillColor(teal);c.rect(23,96,155,10,fill=1,stroke=0)
  c.setStrokeColor(teal);c.setDash(3,3)
  for x in [50,100,150]:c.line(x,111,x,132)
  c.setDash();c.line(100,96,100,63);c.line(100,63,220,63)
  c.setFillColor(white);c.setStrokeColor(navy);c.roundRect(220,43,220,38,4,fill=1)
  t(234,58,'射频前端与 GNSS 接收电路')
  t(191,111,'表圈中的外部天线部分')
  t(191,92,'壳内导电部件／第二天线')
  t(22,23,'虚线表示电场耦合；此方案不要求上下导体直接金属相连。',9)
story.append(Diagram())
H('4. 对设计与分析的启示（工程推论）')
P('应把表圈、壳内导体、主板地、馈电连接以及绝缘间隔作为一个整体分析。导体相邻不等于直流相连；直流导通也不能单独证明该连接承担馈电功能。')
P('改变表圈尺寸、金属接触方式或附近结构，可能改变天线匹配和接收表现。仅复制主板外轮廓，不能复现 EXO 天线性能；需要射频测量与整机验证。')
story.append(PageBreak())
P('与 Fenix 7S 的关系及来源','title')
P('把官方事实、专利可能方案和具体机型识别分开。','sub')
H('5. 对当前 Fenix 7S 拆机照片能作何判断')
P('目前的独立主板照片无法显示完整表圈及壳内天线结构。板边弹簧、触点和金属片可能涉及馈电、接地或其他连接，不能单凭形状逐一归类。')
box('当前结论：表圈是调查 Fenix 7S GNSS 天线的重点区域，但本次官方资料不足以确认该机每个触点的位置和用途。蓝牙天线是否位于同一结构、是否与其他无线功能共用，也不能由 EXO 名称推出。')
P('若继续分析，应将表圈背面、壳体内壁和主板触点的位置对应起来，再结合走线、匹配元件和测量结果判断。此前绘制的“含金属凸出物外形”属于机械轮廓，不能作为天线功能标注。')
H('6. 可点击的原始来源')
sources=[
('[1] Garmin 官方博客：Celebrating 10 Years of Garmin fēnix','https://www.garmin.com/en-US/blog/outdoor/celebrating-10-years-of-garmin-fenix/','2022-07-26，作者 Jon Hosler。重点阅读 “Fēnix 3: fēnix in full color” 一节。'),
('[2] Garmin 官方产品页：fēnix 3','https://www.garmin.com.sg/products/discontinued/fenix3-silve-bundle/','已停产产品页，部件号 010-01338-15。用于确认不锈钢 EXO 与 GPS／GLONASS 的官方表述。'),
('[3] 佳明专利：US20140225786A1','https://patents.google.com/patent/US20140225786A1/en','Watch with bezel antenna configuration；申请人 Garmin Switzerland GmbH。阅读摘要、图 1-6 与具体实施方式；授权版本 US9172148B2。Google Patents 为公开文本载体。')]
for title,url,note in sources:
 P(f'<link href="{url}" color="#137c87">{title}</link>', 'b');P(note,'small')
P('以上网页核查日期均为 2026-11-04。专利用于解释公开结构思路，不构成具体机型实施证明或专利法律意见。','small')
def footer(c,doc):
 c.setStrokeColor(HexColor('#d1dfe3'));c.line(52,48,543,48);c.setFont('STSong-Light',9);c.setFillColor(gray);c.drawString(52,33,'佳明 EXO 表圈天线技术 ｜ 公开资料整理');c.drawRightString(543,33,str(doc.page))
doc=SimpleDocTemplate(str(root/'docs/Garmin_EXO_Bezel_Antenna.pdf'),pagesize=(595.28,841.89),rightMargin=56,leftMargin=56,topMargin=48,bottomMargin=67,title='佳明 EXO 表圈天线技术',author='公开资料整理')
doc.build(story,onFirstPage=footer,onLaterPages=footer)
print('Created EXO document')
