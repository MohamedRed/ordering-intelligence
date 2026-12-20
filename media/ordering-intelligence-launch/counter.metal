float3 kitchen(Sheet a,float2 uv,float t){
    float2 p=uv+float2(690,440);
    float3 c=readAt(a,p,float4(0,0,1380,880)).rgb;
    float fields=ease(5.83,6.64,t);
    if(p.y<211.||p.x<458.||p.x>1140.||p.y>540.)c=mix(float3(1.),c,fields);
    float m=arrive(5.09,.64,t);
    float2 note=p-float2(747,349.+17.*(1.-m));
    c=over(c,readAt(a,note,float4(1400,700,350,80)),m);
    float first=ease(8.96,9.28,t),second=ease(11.7,12.,t);
    float3 weights=float3(1.-first,first-second,second);
    weights=smoothstep(.37,.95,weights);
    float press=bell((t-8.97)/.089)+bell((t-11.72)/.089);
    float2 b=(p-float2(913,751))/(1.-.034*press);
    float d=sd(b,float2(398,52),20);
    c=mix(c,float3(.18,.19,.71),.18*bell((d-5.)/15.));
    float3 blue=mix(float3(.25,.22,.8),float3(.364,.34,.971),.56-b.y/119.);
    float3 fill=mix(blue,float3(.015,.51,.36),second);
    c=mix(c,fill*(1.-press*.14),cover(d));
    for(int i=0;i<3;i++){
        if(weights[i]<=0.)continue;
        float shift=28.*(float(i)-first-second);
        float2 off=float2(0,shift);
        c=over(c,readAt(a,p-float2(731,48)-off,float4(1400,100*i,600,58)),weights[i]);
        c=over(c,readAt(a,p-float2(22,265)-off,float4(1400,100*i+60,315,40)),weights[i]);
        c=over(c,readAt(a,b+float2(310,50)-off,float4(1400,350+100*i,620,100)),weights[i]);
    }
    for(int i=0;i<2;i++){
        float when=i==0?8.97:11.72;
        float dt=t-when;
        if(dt<-.55||dt>.58)continue;
        float2 touch=p-float2(1133,749);
        float mag=length(touch);
        float halo=arrive(-.52,.38,dt)*(1.-ease(.05,.41,dt));
        c=mix(c,float3(1.),halo*(.27*cover(mag-29.+6.*press)+.63*cover(mag-13.+3.*press)));
        if(dt>0.){
            float r=18.+95.*arrive(0.,.62,dt);
            c=mix(c,float3(.83,.86,1.),.65*(1.-ease(.02,.56,dt))*cover(abs(mag-r)-1.6));
        }
    }
    return c;
}
// A stack of backlit curved sheets under the lock screen.
float3 wallpaper(Sheet a,float2 uv,float t){
    float2 v=rot(uv/550.,-.55);
    float3 c=mix(float3(.085,.09,.34),float3(.23,.46,.96),smoothstep(-.91,.21,v.y));
    for(int j=0;j<4;j++){
        float shift=.26*j;
        float d=v.y-.33*sin(v.x*2.7+shift*3.+t*.27)-shift+.25;
        float3 edge=mix(float3(.78,.88,1.),float3(.78,.65,1.),float(j)/3.);
        float3 shade=mix(float3(.076,.13,.59),float3(.2,.08,.39),float(j)/3.);
        float3 sheet=mix(shade,edge,exp(-max(0.,d)*(4.+j)));
        c=mix(c,sheet,smoothstep(-.012,.013,d));
        c+=float3(.13,.17,.21)*bell(d/.018);
    }
    return over(c,readAt(a,uv+float2(300,610),float4(0,1300,600,1220)));
}
