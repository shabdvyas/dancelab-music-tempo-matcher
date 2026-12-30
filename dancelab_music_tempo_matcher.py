"""Music Tempo Matcher - fit songs to choreography tempos."""
from dataclasses import dataclass

@dataclass
class Song:
    title:str; artist:str; bpm:float; energy:int

SONGS=[Song("Midnight Groove","The Wanderers",96,6),Song("Neon Skyline","Pulsewave",128,9),
 Song("Slow Bloom","Aria Vale",72,3),Song("Street Carnival","Bloco Nine",132,10),
 Song("Golden Hour","Mira Sol",104,5),Song("Bass Cathedral","KVR",140,9),
 Song("Paper Moon","The Wanderers",88,4),Song("Monsoon Rain","Aria Vale",116,7),
 Song("Cinder","KVR",150,10),Song("First Light","Mira Sol",100,5)]

def match(target_bpm, tolerance=6):
    results=[]
    for s in SONGS:
        for mode,eff in (("normal",s.bpm),("half-time",s.bpm/2),("double-time",s.bpm*2)):
            if abs(eff-target_bpm)<=tolerance:
                shift=(target_bpm/eff-1)*100
                results.append((abs(eff-target_bpm),s.title,mode,eff,shift))
    return sorted(results)

def ramp_playlist(start=90,end=135,steps=5):
    targets=[start+(end-start)*i/(steps-1) for i in range(steps)]
    picked=[]; used=set()
    for t in targets:
        cands=[s for s in SONGS if s.title not in used]
        best=min(cands,key=lambda s:abs(s.bpm-t))
        used.add(best.title); picked.append((round(t),best))
    return picked

def demo():
    print("=== Music Tempo Matcher ===")
    print("Songs matching a 128 BPM choreography (+/-6):")
    for diff,title,mode,eff,shift in match(128):
        print(f"  {title:<16} {mode:<11} effective {eff:.0f} BPM, pitch shift {shift:+.1f}% to hit 128")
    print("\nSongs matching a 64 BPM lyrical piece (half-time counts):")
    for diff,title,mode,eff,shift in match(64):
        print(f"  {title:<16} {mode:<11} effective {eff:.0f} BPM")
    print("\nWarm-up ramp playlist 90 -> 135 BPM:")
    for target,song in ramp_playlist():
        print(f"  target {target} BPM -> {song.title} ({song.bpm} BPM, energy {song.energy})")

if __name__=="__main__":
    demo()
