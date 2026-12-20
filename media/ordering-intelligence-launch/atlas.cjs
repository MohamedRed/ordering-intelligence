const {canvas,c,text,box,icon,logo,grad,group}=require('./draw.cjs')
const {loadImage}=require('@napi-rs/canvas')
const fs=require('node:fs')
const detail=require('./counter.cjs')
function titles(){
  const center=(s,y,size,color='white',weight=500)=>text(s,960,y,size,color,weight,-.058,'center')
  center('Two Margheritas.',1042,130)
  center('One without basil.',1202,130)
  group(1,650,1290,1,()=>{
    icon('call',13,14,39,'#c4caff',1.9)
    text('AI phone order',73,48,38,'#d3d6f6',500,-.026)
  })
  text('A text when',645,1570,125,'white',500,-.062)
  text('it’s ready.',645,1725,125,'#bec2ff',500,-.062)
  center('Ordering Intelligence',2774,155,grad(0,2630,0,2800,'#fff','#e1e3fc'))
  group(1,840,2870,1,()=>{
    text('by',0,45,43,'#bbbfd8',400,-.04)
    logo(81,0,164,'white')
  })
}
function mobile(){
  group(1,0,1300,1,()=>{
    box(203,20,194,55,28,'#050509')
    box(352,37,21,21,11,'#111220')
    box(356,39,10,9,5,'#212541')
    for(let j=0;j<4;j++)box(431+j*8,52-j*4,6,9+j*4,2,'white')
    icon('wifi',470,31,35,'white',2.3)
    box(512,39,39,20,6,null,'#ffffffbb',1.7);box(515,42,32,14,4,'#fff');box(554,45,3,8,1.5,'#ffffffbb')
    text('19:42',300,335,182,'#fafaff',500,-.068,'center')
    box(180,1190,240,8,4,'white')
  })
  group(1,650,1840,1,()=>{
    box(0,0,750,159,42,grad(60,0,465,220,'#fffffffa','#e2e7fffa'))
    box(27,29,100,100,24,grad(0,29,0,130,'#60e775','#0abe48'))
    c.fillStyle='white';c.beginPath();c.ellipse(77,78,36,30,0,0,Math.PI*2);c.fill()
    c.beginPath();c.moveTo(56,97);c.lineTo(48,110);c.lineTo(75,101);c.fill()
    text('Order #042',154,66,35,'#11131b',600,-.031)
    text('now',707,64,25,'#626676',400,-.02,'right')
    text('Your order is ready for pickup.',154,113,36,'#222435',400,-.025)
  })
}
async function build(){
  detail(await loadImage(process.argv[2]))
  titles();mobile()
  fs.writeFileSync('atlas.rgba',canvas.data())
}
build().catch(e=>{console.error(e);process.exitCode=1})
