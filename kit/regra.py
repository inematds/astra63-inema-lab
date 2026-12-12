import json
def classificar(s):
 if not s:return 'sem_recibo'
 for t,k in [('teto','prazo'),('qa','apelo'),('pending','espera'),('publicar','publicacao'),('fatos','fatos'),('revisor','revisao')]:
  if t in s.lower():return k
 return 'tecnico'
def ajustada(s):
 return 'espera' if 'download do avatar' in s.lower() else classificar(s)
