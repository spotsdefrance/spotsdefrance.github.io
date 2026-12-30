# raccord.sh sN : ecart entre la derniere et la premiere image de la boucle, compare a un pas normal (doivent etre proches)
cd /home/claude/m5; ./${M:-monde2} $1 7200 7199 0 1 | python3 -c "
import sys,numpy as np
a=[np.frombuffer(sys.stdin.buffer.read(6220800),'u1').astype(int) for _ in range(3)];print('raccord',abs(a[1]-a[0]).mean().round(3),'pas',abs(a[2]-a[1]).mean().round(3))"
