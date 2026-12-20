const {createCanvas}=require('@napi-rs/canvas')
const {draw}=require('./movie.cjs')
const times=process.argv.slice(2).map(Number)
let w=times.length===1?1440:768,h=w*9/16,cols=times.length===1?1:2
let sheet=createCanvas(w*cols,Math.ceil(times.length/cols)*h),ctx=sheet.getContext('2d')
for(let [i,t] of times.entries())ctx.drawImage(draw(t),i%cols*w,Math.floor(i/cols)*h,w,h)
require('node:fs').writeFileSync('review.jpg',sheet.toBuffer('image/jpeg',94))
