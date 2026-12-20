// Analytic capsule normals give the fluted glass curved reflections at any scale.
float3 glass(float3 bg,float2 q,float time,float scale,float strength){
    q.x += 9.*sin(q.y*.005+time);
    float j=round(q.x/33.);
    float u=j/26.;
    float s=time*4.4;
    float f=sin(10.*u-s)*.55+.45*sin(19.*u+s*.72);
    float g=sin(6.*u+s*.58);
    float amp=(185.+92.*f+54.*g)*exp(-u*u*2.8)*strength;
    float axis=31.*sin(5.*u+time*2.)*exp(-u*u*2.);
    float2 v=float2(q.x-j*33.,q.y-axis);
    float3 col=mix(float3(.19,.26,1.),float3(.62,.27,.99),smoothstep(-.47,.55,u));
    col=mix(col,float3(.13,.72,1.),bell((u+.28+.21*sin(s*.52))/.29));
    bg+=col*(.24*bell(v.y/218.)+.17*bell(v.y/77.))*bell(u*1.35);
    float h=max(1.,amp);
    v.y-=clamp(v.y,-h,h);
    float r=14.35-3.*smoothstep(.71,1.2,abs(u));
    float d=length(v)-r;
    if(d>1.5/scale)return bg;
    float2 norm=v/r;
    float nz=sqrt(max(0.,1.-dot(norm,norm)));
    float x=norm.x,y=(q.y-axis)/(h+22.);
    float a=x+.18*y+.105*sin(j*.51+s*.31)+norm.y*.21;
    float edge=pow(1.-nz,1.85);
    float caustic=sin(6.*u+1.95*y-.77*s+.8*nz);
    float3 body=col*(.32+.23*caustic+.33*bell((a+.42)/.26)+.34*bell((a-.81)/.14));
    body+=float3(.23,.22,.46)*bell((a+.63)/.22);
    body+=float3(.57,.73,.98)*bell((a+.66)/.06)*(.66-.31*y);
    body+=float3(.36,.51,.92)*bell((a-.79)/.038);
    body+=float3(.41,.5,.76)*edge+float3(.22,.34,.58)*abs(norm.y);
    body+=float3(.89,.97,1.)*bell((norm.y+.62)/.14)*bell((x+.38)/.39);
    body+=float3(.53,.82,1.)*bell((a-.28)/.19)*bell((y-.44*caustic)/.18);
    body+=float3(.58,.73,1.)*bell((y+.74+.17*sin(u*6.+s*.3))/.19)*bell((x+.35)/.52);
    return mix(bg,body,cover(d,.7/scale)*(1.-smoothstep(.84,1.11,abs(u))));
}
float3 voice(Sheet a,float3 c,float2 p,float t){
    float settle=arrive(.04,1.84,t),out=ease(3.62,4.43,t);
    float zoom=.925+4.75*(1.-settle)+9.*out*out;
    float2 q=rot(p-float2(0.,246.*settle*(1.-out)),.53*(1.-settle)+.46*out)/zoom;
    q.x-=105.*(1.-settle);
    c=glass(c,q,t,zoom,.625+.081*sin(8.*t));
    float fade=1.-ease(3.53,3.90,t);
    float e=arrive(.44,.76,t);
    c=typeAt(c,a,p,float2(0,-355.+38.*(1.-e)),float4(650,1290,338,78),1.,fade*e);
    for(int i=0;i<2;i++){
        float at=i==0?.59:1.88;
        float2 off=float2(0,-196.+144.*i+62.*(1.-arrive(at,.73,t)));
        float4 glyph=readAt(a,p-off+float2(960,80),float4(0,919+160*i,1920,160));
        float l=ease(at,at+.41,t-.00046*(p.x+485.));
        if(i)glyph.xyz*=float3(.74,.77,1.);
        c=over(c,glyph,fade*l);
    }
    return c;
}
float3 brand(Sheet a,float3 c,float2 p,float t){
    float e=arrive(16.33,1.42,t);
    float z=.46+2.75*(1.-e)-.018*(t-18.);
    float2 q=rot(p-float2(0,-216.*e),-.31*(1.-e))/z;
    c=glass(c,q,16.5+.29*(t-16.5),z,.79);
    float h=arrive(16.76,1.,t),k=arrive(17.08,.95,t);
    c=typeAt(c,a,p,float2(0,37.+68.*(1.-h)),float4(0,2625,1920,200),.969+.007*(t-17.),h);
    return typeAt(c,a,p,float2(0,218.+27.*(1.-k)),float4(815,2840,290,141),1.,k);
}
