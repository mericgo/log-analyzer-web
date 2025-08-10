import os
from flask import Flask, render_template, request, redirect, url_for, send_from_directory, flash
from werkzeug.utils import secure_filename
from dotenv import load_dotenv
import pandas as pd
from anomaly_detection import aggregate_from_file, detect_anomalies
from ai_summary import summarize_anomalies

load_dotenv()
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXT = {'csv', 'log', 'txt'}
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs('output', exist_ok=True)

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.secret_key = os.getenv('FLASK_SECRET', 'change-this-secret')

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXT

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        if 'logfile' not in request.files:
            flash('Dosya seçilmedi')
            return redirect(request.url)
        file = request.files['logfile']
        if file.filename == '':
            flash('Dosya seçilmedi')
            return redirect(request.url)
        if file and allowed_file(file.filename):
            fname = secure_filename(file.filename)
            fpath = os.path.join(app.config['UPLOAD_FOLDER'], fname)
            file.save(fpath)
            return redirect(url_for('results', filename=fname))
        else:
            flash('İzin verilen dosya tipleri: csv, log, txt')
            return redirect(request.url)
    return render_template('index.html')

@app.route('/results/<filename>')
def results(filename):
    fpath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    try:
        agg = aggregate_from_file(fpath)
        detected = detect_anomalies(agg, contamination=0.15)
        anomalies = detected[detected['anomaly']].to_dict(orient='records')
        summary = summarize_anomalies(anomalies)
        # Save plot
        from visualize import plot_agg
        plot_path = os.path.join('output', filename + '_plot.png')
        plot_agg(detected, save_path=plot_path)
        detected.to_csv(os.path.join('output', filename + '_results.csv'), index=False)
        return render_template('results.html', plot_file=plot_path, summary=summary, table=detected.to_html(classes='table table-sm', index=False))
    except Exception as e:
        return f'Analiz sırasında hata oluştu: {e}'

@app.route('/download/<path:filename>')
def download_file(filename):
    return send_from_directory('.', filename, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
