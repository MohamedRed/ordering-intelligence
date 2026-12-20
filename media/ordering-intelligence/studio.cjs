const {createCanvas,Path2D}=require('@napi-rs/canvas')
const fs=require('node:fs'), path=require('node:path')
const root=process.env.OI || path.resolve(__dirname,'../..')
const mark=new Path2D(fs.readFileSync(path.join(root,'splash-liive copy.svg'),'utf8').match(/ d="([^"]+)"/)[1])
const width=1920,height=1080
const canvas=createCanvas(width,height), c=canvas.getContext('2d')
const clamp=x=>Math.max(0,Math.min(1,x))
const ramp=(a,b,t)=>clamp((t-a)/(b-a))
const ease=(a,b,t)=>{let x=ramp(a,b,t);return x*x*x*(10+x*(6*x-15))}
const pop=(a,b,t)=>1-(1-ramp(a,b,t))**4
const mix=(a,b,f)=>a+(b-a)*f
function group(alpha,x,y,scale,fn,rotate=0){
  if(alpha<=0)return
  c.save();c.globalAlpha*=clamp(alpha);c.translate(x,y);c.scale(scale,scale)
  if(rotate)c.rotate(rotate)
  fn();c.restore()
}
function box(x,y,w,h,r,fill,line,lw=1){
  c.beginPath();c.roundRect(x,y,w,h,r)
  if(fill){c.fillStyle=fill;c.fill()}
  if(line){c.strokeStyle=line;c.lineWidth=lw;c.stroke()}
}
function text(s,x,y,size,color='white',weight=500,spacing=-.035,align='left',family='Helvetica Neue'){
  c.font=weight+' '+size+'px "'+family+'"'
  c.letterSpacing=(spacing*size)+'px';c.fillStyle=color;c.textAlign=align
  c.fillText(s,x,y)
  return c.measureText(s).width
}
function grad(x,y,X,Y,...colors){
  let g=c.createLinearGradient(x,y,X,Y)
  colors.forEach((col,i)=>g.addColorStop(i/(colors.length-1),col))
  return g
}
function glow(x,y,w,h,color){
  c.save();c.translate(x,y);c.scale(w,h)
  let g=c.createRadialGradient(0,0,0,0,0,1)
  g.addColorStop(0,color);g.addColorStop(1,color.slice(0,7)+'00')
  c.fillStyle=g;c.fillRect(-1,-1,2,2);c.restore()
}
function icon(name,x,y,size,color='white',lw=1.7){
  const paths={
    call:'M5 3H3C2 3 2 5 2.5 7C4 15 10 21 18 22C20 22 21 21 21 20V17L16 14L13 16C10 14 8 12 7 10L9.5 7L7 3Z',
    check:'M4 12L9.7 17.5L20 6.5',
    bag:'M4 7H20L21 21H3ZM8 9V6A4 4 0 0 1 16 6V9',
    time:'M21 12A9 9 0 1 1 3 12A9 9 0 1 1 21 12ZM12 7V12L15 14',
    arrow:'M4 12H20M14 6L20 12L14 18',
    invoice:'M5 3H19V21L15.5 19L12 21L8.5 19L5 21ZM9 8H15M9 12H15',
    message:'M21 11.5C21 16 17 19 12 19Q10 19 8 18L3 20L4.5 15.5Q3 14 3 11.5C3 7 7 4 12 4S21 7 21 11.5Z',
    search:'M17 10A7 7 0 1 1 3 10A7 7 0 1 1 17 10ZM15 15L21 21',
    wifi:'M3 8Q12 1 21 8M6 12Q12 7 18 12M9 16Q12 13 15 16M12 19V19.2',
    menu:'M3 6H21M3 12H21M3 18H21'
  }
  group(1,x,y,size/24,()=>{c.lineCap='round';c.lineJoin='round';c.lineWidth=lw;c.strokeStyle=color;c.stroke(new Path2D(paths[name]))})
}
function logo(x,y,w,col){
  group(1,x,y,w/256,()=>{c.translate(-128,-215);c.fillStyle=col;c.fill(mark,'evenodd')})
}
const noise=createCanvas(256,256),nc=noise.getContext('2d'),n=nc.createImageData(256,256)
let seed=806
for(let i=0;i<n.data.length;i+=4){
  seed=(Math.imul(seed,1664525)+1013904223)>>>0
  n.data[i]=n.data[i+1]=n.data[i+2]=seed>>>24
  n.data[i+3]=255
}
nc.putImageData(n,0,0)
const grain=c.createPattern(noise,'repeat')
function finish(){
  c.save();c.globalAlpha=.023;c.fillStyle=grain;c.fillRect(0,0,width,height);c.restore()
}
module.exports={canvas,c,group,box,grad,glow,icon,logo,text,ramp,pop,ease,mix,finish}
