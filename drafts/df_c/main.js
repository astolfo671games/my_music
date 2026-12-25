t2 = -1;
for(t = 0; t < 2**13; t++){
    t1 = t*330/5E3|0;
    if(t2 != t1) console.log((1E5*Math.sin(t*330/5E3|0)&64)>>6);
    t2 = t1;
}