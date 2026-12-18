"""Scoring core: local rights notebook, no network, stdlib only."""
CONFIG={'n': 1542, 'name': 'Child Rights Guide', 'port': 15420, 'palette': '#f472b6', 'cmd': 'guide', 'demo': {'age': 10, 'flag': False, 'items': [{'title': 'Birth certificate and documents', 'category': 'identity', 'status': 'done', 'weight': 3, 'days': 0, 'evidence': True, 'severity': 2}, {'title': 'Vaccination card up to date', 'category': 'health', 'status': 'progress', 'weight': 3, 'days': 7, 'evidence': True, 'severity': 3}, {'title': 'School enrollment confirmed', 'category': 'education', 'status': 'done', 'weight': 3, 'days': 0, 'evidence': True, 'severity': 2}, {'title': 'Safe play and leisure time', 'category': 'play', 'status': 'pending', 'weight': 1, 'days': 5, 'evidence': False, 'severity': 1}, {'title': 'Protection from violence plan', 'category': 'protection', 'status': 'urgent', 'weight': 4, 'days': 2, 'evidence': False, 'severity': 5}, {'title': 'Voice heard in family decisions', 'category': 'protection', 'status': 'progress', 'weight': 2, 'days': 3, 'evidence': False, 'severity': 2}]}, 'notes': {'disclaimer': {'en': 'Educational organizer only — not legal advice and not a substitute for a lawyer, public defender, school, union or official body.', 'pt': 'Organizador educacional apenas — não é aconselhamento jurídico nem substitui advogado, defensoria, escola, sindicato ou órgão oficial.', 'es': 'Organizador educativo solamente — no es asesoría jurídica ni sustituye a un abogado, defensoría, escuela, sindicato u organismo oficial.'}, 'age80': {'en': 'Age 80+: special priority attention generally applies — confirm locally.', 'pt': '80 anos ou mais: em geral há prioridade especial de atendimento — confirme localmente.', 'es': '80 años o más: en general hay prioridad especial de atención — confirme localmente.'}, 'transport65': {'en': 'Age 65+: free urban public transport is a common right — check the local card rules.', 'pt': '65 anos ou mais: transporte público urbano gratuito é direito comum — confira as regras locais do cartão.', 'es': '65 años o más: el transporte público urbano gratuito es un derecho común — revise las reglas locales de la tarjeta.'}, 'child': {'en': 'Age bracket: child (under 12 in the Brazilian ECA framing).', 'pt': 'Faixa etária: criança (menos de 12 anos no enquadramento do ECA).', 'es': 'Franja etaria: niño/a (menos de 12 años en el marco del ECA brasileño).'}, 'adolescent': {'en': 'Age bracket: adolescent (12–17 in the Brazilian ECA framing).', 'pt': 'Faixa etária: adolescente (12–17 anos no enquadramento do ECA).', 'es': 'Franja etaria: adolescente (12–17 años en el marco del ECA brasileño).'}, 'adult_out': {'en': 'Age 18+: outside child/adolescent scope — use adult rights channels.', 'pt': '18 anos ou mais: fora do escopo criança/adolescente — use canais de direitos de adultos.', 'es': '18 años o más: fuera del alcance niñez/adolescencia — use canales de derechos de adultos.'}, 'waiting_long': {'en': 'A request has waited over 15 days: ask for a written protocol number and deadline.', 'pt': 'Um pedido espera há mais de 15 dias: peça número de protocolo e prazo por escrito.', 'es': 'Una solicitud espera hace más de 15 días: pida número de protocolo y plazo por escrito.'}, 'pattern_repeat': {'en': 'Repeated category: treat as a pattern, not isolated incidents, when reporting.', 'pt': 'Categoria repetida: trate como padrão, não incidentes isolados, ao relatar.', 'es': 'Categoría repetida: trátela como patrón, no incidentes aislados, al informar.'}, 'severity_high': {'en': 'High-severity item present: prioritize safety and a trusted adult/professional today.', 'pt': 'Item de alta gravidade presente: priorize segurança e um adulto/profissional de confiança hoje.', 'es': 'Elemento de alta gravedad presente: priorice la seguridad y un adulto/profesional de confianza hoy.'}, 'retaliation': {'en': 'Retaliation risk flagged: keep copies outside work systems and seek union/legal support before reporting.', 'pt': 'Risco de retaliação sinalizado: guarde cópias fora dos sistemas do trabalho e busque apoio sindical/jurídico antes de denunciar.', 'es': 'Riesgo de represalias señalado: guarde copias fuera de los sistemas laborales y busque apoyo sindical/jurídico antes de denunciar.'}, 'evidence_low': {'en': 'Evidence coverage is low: save dates, messages and witness names privately.', 'pt': 'Cobertura de evidências baixa: guarde datas, mensagens e nomes de testemunhas em privado.', 'es': 'Cobertura de evidencia baja: guarde fechas, mensajes y nombres de testigos en privado.'}, 'evidence_good': {'en': 'Evidence coverage is good: keep originals unchanged and backed up.', 'pt': 'Cobertura de evidências boa: mantenha originais inalterados e com backup.', 'es': 'Cobertura de evidencia buena: mantenga los originales sin cambios y con respaldo.'}}}
POINTS={"done":100,"progress":60,"pending":25,"urgent":0,"missing":0}
def validate(data):
    if not isinstance(data,dict): raise ValueError("input must be a JSON object")
    items=data.get("items")
    if not isinstance(items,list) or not items: raise ValueError("items must be a non-empty array")
    age=data.get("age",0)
    if not isinstance(age,(int,float)) or age<0 or age>120: raise ValueError("age must be 0-120")
    if CONFIG["n"] in (1541,1542) and age<1: raise ValueError("age is required (1-120)")
    out=[]
    for i,raw in enumerate(items):
        if not isinstance(raw,dict): raise ValueError(f"items[{i}] must be an object")
        it={"title":str(raw.get("title","")),"category":str(raw.get("category","general")),
            "status":str(raw.get("status","pending")),"weight":raw.get("weight",1),
            "days":raw.get("days",0),"evidence":bool(raw.get("evidence",False)),
            "severity":raw.get("severity",1)}
        if not it["title"]: raise ValueError(f"items[{i}].title is required")
        if it["status"] not in POINTS: raise ValueError(f"items[{i}].status invalid: {it['status']}")
        if not (0<it["weight"]<=10): raise ValueError(f"items[{i}].weight must be 1-10")
        if not (0<=it["days"]<=3650): raise ValueError(f"items[{i}].days out of range")
        if not (1<=it["severity"]<=5): raise ValueError(f"items[{i}].severity must be 1-5")
        out.append(it)
    return age,bool(data.get("flag",False)),out
def analyze(data):
    age,flag,items=validate(data)
    tw=sum(i["weight"] for i in items)
    score=round(sum(POINTS[i["status"]]*i["weight"] for i in items)/tw)
    level="strong" if score>=80 else "progressing" if score>=55 else "attention" if score>=30 else "urgent"
    counts={"total":len(items),"done":sum(i["status"]=="done" for i in items),
      "urgent":sum(i["status"] in ("urgent","missing") for i in items),
      "pending":sum(i["status"]=="pending" for i in items),
      "progress":sum(i["status"]=="progress" for i in items)}
    evidence_pct=round(100*sum(i["evidence"] for i in items)/len(items))
    pri=sorted([i for i in items if i["status"] in ("urgent","missing","pending")],
               key=lambda i:(i["status"]=="pending",-i["weight"],-i["days"],i["title"]))[:5]
    priorities=[{k:i[k] for k in ("title","category","status","days","severity")} for i in pri]
    cats={}
    for i in items:
        s,w=cats.get(i["category"],(0,0)); cats[i["category"]]=(s+POINTS[i["status"]]*i["weight"],w+i["weight"])
    categories=[{"category":c,"score":round(s/w)} for c,(s,w) in sorted(cats.items())]
    notes=["disclaimer"]
    if CONFIG["n"]==1541:
        if age>=80: notes.append("age80")
        if age>=65: notes.append("transport65")
    if CONFIG["n"]==1542:
        notes.append("child" if age<12 else "adolescent" if age<18 else "adult_out")
    if any(i["days"]>15 and i["status"]!="done" for i in items): notes.append("waiting_long")
    seen={}
    for i in items:
        if i["status"]!="done": seen[i["category"]]=seen.get(i["category"],0)+1
    if any(v>=2 for v in seen.values()): notes.append("pattern_repeat")
    if any(i["severity"]>=5 and i["status"]=="urgent" for i in items): notes.append("severity_high")
    if flag: notes.append("retaliation")
    notes.append("evidence_low" if evidence_pct<50 else "evidence_good")
    return {"agente":f"ara{CONFIG['n']}","score":score,"level":level,"counts":counts,
      "evidence_pct":evidence_pct,"priorities":priorities,"categories":categories,
      "notes":notes,"reference_date":"2026-12-18"}
def demo():
    return {"input":CONFIG["demo"],"result":analyze(CONFIG["demo"])}
def grafico():
    r=analyze(CONFIG["demo"]); rows=[]
    for i,c in enumerate(r["categories"]):
        y=70+i*56; wdt=round(c["score"]*4.2)
        rows.append(f'<text x="30" y="{y+22}" fill="#e2e8f0" font-family="sans-serif" font-size="17">{c["category"]}</text>'
          f'<rect x="230" y="{y}" width="420" height="30" rx="9" fill="#1e293b"/>'
          f'<rect x="230" y="{y}" width="{wdt}" height="30" rx="9" fill="{CONFIG["palette"]}"/>'
          f'<text x="665" y="{y+22}" fill="#e2e8f0" font-family="sans-serif" font-size="17">{c["score"]}</text>')
    h=110+len(r["categories"])*56
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 {h}" width="720" height="{h}">'
      f'<rect width="720" height="{h}" rx="18" fill="#0b0f17"/>'
      f'<text x="30" y="42" fill="{CONFIG["palette"]}" font-family="sans-serif" font-size="23" font-weight="bold">'
      f'ARA {CONFIG["n"]} · category scores · demo {r["score"]}/100</text>\n'+"\n".join(rows)+"\n</svg>\n")
def note_text(code,lang="en"):
    return CONFIG["notes"].get(code,{}).get(lang,code)
