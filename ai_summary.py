import os
import openai
from dotenv import load_dotenv
from typing import List
load_dotenv()
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
if OPENAI_API_KEY:
    openai.api_key = OPENAI_API_KEY

def summarize_anomalies(anomalies: List[dict], max_tokens: int = 150) -> str:
    if not anomalies:
        return 'Herhangi bir anomali tespit edilmedi.'
    prompt = 'Aşağıdaki anomali kayıtlarını özetle ve olası nedenleri kısa madde halinde yaz:\n\n'
    for a in anomalies:
        prompt += f"- Zaman: {a['timestamp']}, count={a['count']}, errors={a['errors']}, uniq_ips={a['uniq_ips']}, score={a.get('anomaly_score', '')}\n"
    prompt += '\nKısa, net ve teknik bir Türkçe özet ver.'
    if not OPENAI_API_KEY:
        lines = [f"{a['timestamp']}: errors={a['errors']}, uniq_ips={a['uniq_ips']}, score={a.get('anomaly_score'):.3f}" for a in anomalies]
        return 'API anahtarı bulunamadı. Local özet:\n' + '\n'.join(lines)
    try:
        resp = openai.ChatCompletion.create(
            model='gpt-4o-mini',
            messages=[{'role':'user','content':prompt}],
            max_tokens=max_tokens,
            temperature=0.2,
        )
        return resp['choices'][0]['message']['content'].strip()
    except Exception as e:
        return f'OpenAI çağrısında hata: {e}'
