import datetime, random
E=["오늘은 토큰이 다 떨어져서 쉼","AI가 기분이 안 좋아 보여서 쉼","Wi-Fi가 느려서 쉼","날씨가 너무 좋아서 쉼","날씨가 너무 안 좋아서 쉼",
"어제 너무 많이 쉬어서 오늘도 쉼","의자가 불편해서 누워서 쉼","모니터가 눈부셔서 쉼","월요일이라 쉼","금요일이라 쉼","수요일은 애매해서 쉼",
"커밋 메시지 생각하기 귀찮아서 쉼","AI가 '다시 시도해 주세요' 해서 쉼","README 꾸미느라 쉼","쉬는 것도 귀찮지만 쉼","배가 불러서 쉼","배가 고파서 쉼"]
d=datetime.datetime.utcnow()+datetime.timedelta(hours=9)
random.seed(d.strftime('%Y%m%d'))
t=random.choice(E)
open('assets/excuse.svg','w').write(f'''<svg xmlns="http://www.w3.org/2000/svg" width="840" height="90" viewBox="0 0 840 90"><style>.a{{animation:w 1.2s ease-in-out infinite alternate;transform-origin:420px 52px}}@keyframes w{{from{{transform:rotate(-1.2deg)}}to{{transform:rotate(1.2deg)}}}}</style>
<rect width="840" height="90" rx="12" fill="#111" stroke="#ffcc00" stroke-width="2" stroke-dasharray="10 6"/>
<text x="24" y="26" fill="#ffcc00" style="font-family:monospace;font-size:13px">{d:%Y.%m.%d} 기준 · 매일 자동 갱신</text>
<g class="a"><text x="420" y="64" text-anchor="middle" fill="#fff" style="font-family:'Malgun Gothic','Apple SD Gothic Neo',sans-serif;font-size:26px;font-weight:900">“{t}”</text></g></svg>''')
