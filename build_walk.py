"""Build and check a minimal ATtiny406 production-fixture LED walk.
Run python build_walk.py. This emits self-contained Intel HEX and a listing.
Uses reset defaults incl. /6 prescaler. No fuse writes, bootloader or C runtime.
Only use with the cell removed and a regulated 3 V current-limited fixture.
"""
from pathlib import Path
import struct
PIN=[(8,3),(8,0),(4,3),(0,7),(0,4),(0,2)]  # VPORTx.DIR and bit
BASE=Path(__file__).resolve().parent
words=[];listing=[]
def emit(w,text):
    assert 0<=w<65536
    listing.append(f'{2*len(words):04X}   {w:04X}    {text}')
    words.append(w)
def ldi(r,k):
    assert 16<=r<=31 and 0<=k<256
    emit(0xE000 | ((k&240)<<4) | ((r-16)<<4) | (k&15),f'ldi r{r}, {k}')
def decbr(r,start):
    emit(0x940A|(r<<4),f'dec r{r}')
    k=start-len(words)-1
    assert -64<=k<=63
    emit(0xF401|((k&127)<<3),f'brne byte 0x{2*start:04X}')
def bit(s,addr,i):
    assert 0<=addr<32 and 0<=i<8
    emit({'sbi':0x9A00,'cbi':0x9800,'sbis':0x9B00}[s]|(addr<<3)|i,f'{s} 0x{addr:02X}, {i}')
def jump(start):
    k=start-len(words)-1
    assert -2048<=k<=2047
    emit(0xC000|(k&4095),f'rjmp byte 0x{2*start:04X}')
def wait(t):
    # About 0.230 ms per inner loop at the factory 20 MHz / 6 CPU clock.
    ldi(18,t);outer=len(words)
    ldi(17,255);inner=len(words)
    decbr(17,inner);decbr(18,outer)
def hexline(a,t,data):
    raw=bytes([len(data),a>>8,a&255,t])+data
    return ':'+(raw+bytes([(-sum(raw))&255])).hex().upper()
def assemble():
    ldi(16,8)
    emit(0x9300,'sts 0x0431, r16   ; PORTB.PIN1CTRL pull-up')
    emit(0x0431,'  address word')
    first=len(words)
    for i in range(30):
        listing.append(f'; D{i+1}   hold SW1 to pause blank between steps')
        j=len(words);bit('sbis',6,1);jump(j)
        h,k=divmod(i,5);l=k+int(k>=h)
        a,u=PIN[h];b,v=PIN[l]
        bit('sbi',a+1,u);bit('sbi',a,u);bit('sbi',b,v)
        wait(80)
        bit('cbi',b,v);bit('cbi',a,u);bit('cbi',a+1,u)
        for _ in range(3):wait(225)
    jump(first)
    raw=struct.pack('<'+'H'*len(words),*words)
    assert len(raw)<=4096
    records=[hexline(a,0,raw[a:a+16]) for a in range(0,len(raw),16)]+[hexline(0,1,b'')]
    (BASE/'LED-walk.hex').write_text('\n'.join(records)+'\n',encoding='ascii')
    (BASE/'LED-walk.lst').write_text('\n'.join(listing)+'\n',encoding='ascii')
def verify():
    raw=bytearray()
    for r in (BASE/'LED-walk.hex').read_text().splitlines():
        p=bytes.fromhex(r[1:])
        assert sum(p)%256==0 and len(p)==5+p[0]
        if p[3]==1:break
        assert p[3]==0 and int.from_bytes(p[1:3],'big')==len(raw)
        raw.extend(p[4:-1])
    prog=struct.unpack('<'+'H'*(len(raw)//2),raw)
    # Narrow instruction decoder. Models I/O ordering, not analog LEDs or timing.
    io=[0]*32;reg=[0]*32;pc=0;zero=False;seen=[];paused=0
    for _ in range(14000000):
        op=prog[pc];pc+=1
        if op>>12==14:reg[16+((op>>4)&15)]=((op>>4)&240)|(op&15)
        elif op&0xFE0F==0x9200:
            assert prog[pc]==0x0431 and reg[op>>4&31]==8
            pc+=1
        elif op&0xFE0F==0x940A:
            r=op>>4&31;reg[r]=(reg[r]-1)&255;zero=reg[r]==0
        elif op&0xFC07==0xF401:
            k=op>>3&127
            if not zero:pc+=k-128 if k>63 else k
        elif op>>12==12:
            k=op&4095;pc+=k-4096 if k>2047 else k
            if len(seen)==30:break
        elif op>>8==0x9B:
            assert op&255==49 and not any(io[a] for a in (0,4,8))
            if paused<3:paused+=1
            else:pc+=1
        elif op>>8 in [0x98,0x9A]:
            addr=(op>>3)&31;mask=1<<(op&7)
            if op>>8==0x9A:io[addr]|=mask
            else:io[addr]&=255-mask
            assert sum(io[a].bit_count() for a in (0,4,8))<=2
            high=[j for j,(a,i) in enumerate(PIN) if io[a]&io[a+1]&(1<<i)]
            low=[j for j,(a,i) in enumerate(PIN) if io[a]&~io[a+1]&(1<<i)]
            if high and low:seen.append((high[0],low[0]))
        else:raise AssertionError(hex(op))
    assert seen==[(a,b) for a in range(6) for b in range(6) if a!=b]
    assert paused==3 and pc==3 and not any(io)
    print('HEX verified,',len(raw),'bytes. All 30 source/sink pairs in order, all lines off for pause and restart.')
if __name__=='__main__':
    assemble()
    verify()

