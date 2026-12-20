const {c,group,grad,glow,ease,mix}=require('./studio.cjs')
const {sin,cos,exp,PI}=Math
function base(t){
  c.fillStyle='#06070c';c.fillRect(0,0,1920,1080)
  glow(1050+300*cos(t*.62),870,1420,960,'#22245a4c')
  glow(580,1150,1150,650,'#244aba2e')
}
// Cross sections of two twisting, translucent ribbons. Their displacement is
// driven by the same syllable times as the typographic entrance.
function ribbon(t,cy,amp=1,opacity=1,offset=0){
  if(opacity<=0)return
  group(opacity,0,cy,1,()=>{
    c.globalCompositeOperation='lighter'
    const pulse=[.35,.96,1.45,2.2,2.78,3.3].reduce((p,k)=>p+.55*exp(-(((t-k)/.17)**2)),0)
    const phase=t*1.85+offset
    glow(940+240*sin(phase),20,1080,245,'#3d51da39')
    glow(1120,0,720,145,'#5a66ff1d')
    for(let j=0;j<2;j++){
      let samples=[]
      for(let x=-40;x<1990;x+=10){
        let u=(x-960)/960
        let env=.16+(.84+pulse)*exp(-3.7*u*u)
        let a=phase+j*2.7
        let f=sin(u*5.2+a*.8)*80+sin(u*10-a*1.22)*46+sin(u*15+a*1.6)*19
        let spread=sin(u*5.7-a*.87+j)*114+cos(u*2.5+a)*34
        let warp=cos(8*u+phase*.93+j)*70
        samples.push([x,amp*env*f,amp*env*spread,amp*env*warp])
      }
      let color=j?grad(0,0,1920,0,'#252294','#9770fc','#f5caff','#8987ed','#381998'):
                  grad(0,0,1920,0,'#1529ad','#296aff','#b1e6ff','#597dff','#281c80')
      let alpha=c.globalAlpha
      c.strokeStyle=color
      for(let i=0;i<=78;i++){
        let s=i/78,k=cos(s*PI),v=sin(s*PI)
        let strength=Math.pow(Math.abs(k),14)
        c.beginPath()
        for(let [x,y,d,w] of samples)c.lineTo(x,295*Math.tanh((y+d*k+w*v)/295))
        c.lineWidth=1.12+strength*.78
        c.globalAlpha=alpha*(.05+.065*(1-s)+.12*strength)*(j?.69:1);c.stroke()
        if(i===0||i===78){
          for(let w of [5,18,48]){
            c.lineWidth=w;c.globalAlpha=alpha*(j?.65:1)*.31/Math.sqrt(w);c.stroke()
          }
        }
      }
      c.globalAlpha=alpha
    }
  })
}
function backdrop(t){
  base(t)
  let fold=ease(3.65,4.8,t),exit=ease(7.6,8.8,t)
  if(t<8.8){
    ribbon(t,815+fold*140,mix(.81,.52,fold), (1-exit)*(1-.45*fold))
  }
  let product=ease(3.8,5,t)*(1-ease(13.2,14.8,t))
  if(product>0)group(product,0,0,1,()=>{
    glow(1380,420,940,950,'#565abb55')
    glow(260,1000,1300,740,'#433edb55')
    glow(760,0,1120,340,'#7283ce36')
  })
  if(t>13){
    let lock=ease(13,14.3,t)*(1-ease(16.15,17.25,t))
    group(lock,0,0,1,()=>{
      glow(470,710,990,880,'#5245c482');glow(1370,300,1050,780,'#286bef56')
    })
  }
  if(t>16.2)ribbon(t*.54,900+44*sin(t),.89,ease(16.25,17.45,t)*.9,1.67)
}
module.exports={backdrop,ribbon}
