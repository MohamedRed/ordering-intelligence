const {createCanvas,Path2D}=require('@napi-rs/canvas')
const fs=require('node:fs'), path=require('node:path')
const root=process.env.OI || path.resolve(__dirname,'../..')
const mark=new Path2D(fs.readFileSync(path.join(root,'splash-liive copy.svg'),'utf8').match(/ d="([^"]+)"/)[1])
const width=4096,height=8192
const canvas=createCanvas(width,height), c=canvas.getContext('2d')
const clamp=x=>Math.max(0,Math.min(1,x))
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
function icon(name,x,y,size,color='white',lw=1.7){
  const paths={
    call:'M5 3H3C2 3 2 5 2.5 7C4 15 10 21 18 22C20 22 21 21 21 20V17L16 14L13 16C10 14 8 12 7 10L9.5 7L7 3Z',
    check:'M4 12L9.7 17.5L20 6.5',
    bag:'M4 7H20L21 21H3ZM8 9V6A4 4 0 0 1 16 6V9',
    search:'M17 10A7 7 0 1 1 3 10A7 7 0 1 1 17 10ZM15 15L21 21',
    wifi:'M3 8Q12 1 21 8M6 12Q12 7 18 12M9 16Q12 13 15 16M12 19V19.2',
  }
  group(1,x,y,size/24,()=>{c.lineCap='round';c.lineJoin='round';c.lineWidth=lw;c.strokeStyle=color;c.stroke(new Path2D(paths[name]))})
}
function logo(x,y,w,col){
  group(1,x,y,w/256,()=>{c.translate(-128,-215);c.fillStyle=col;c.fill(mark,'evenodd')})
}
c.scale(2,2)
module.exports={canvas,c,text,box,grad,icon,logo,group}
