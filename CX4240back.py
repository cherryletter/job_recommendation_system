from flask import Flask, request, jsonify, render_template
import pandas as pd
import numpy as np
from joblib import load
import torch
from transformers import BertTokenizer, BertModel
import hdbscan
from collections import Counter

app = Flask(__name__)

# Initialize BERT tokenizer and model
tokenizer = BertTokenizer.from_pretrained('bert-base-uncased')
model = BertModel.from_pretrained('bert-base-uncased')

# Load the pre-trained HDBSCAN model and DataFrame
hdbscan_model_jobs = load("hdbscan_model_jobs.joblib")
df = pd.read_csv("job_titles_cleaned_comp.csv")



@app.route('/')
def index(): 
    return render_template("CX4240UI.html")

def encode_with_bert(texts, tokenizer, model):
    embeddings = []
    for text in texts:
        inputs = tokenizer(text, return_tensors="pt", padding=True, truncation=True, max_length=512)
        inputs = {k: v.to(model.device) for k, v in inputs.items()}
        with torch.no_grad():
            outputs = model(**inputs)
        mean_embedding = outputs.last_hidden_state.mean(dim=1).squeeze().detach()
        embeddings.append(mean_embedding.cpu().numpy())
    return np.array(embeddings)

#def predict_cluster_hdbscan(search_job, tokenizer, model, hdbscan_model):
#    job_embedding = encode_with_bert([search_job], tokenizer, model).reshape(1, -1)
#    cluster_label = hdbscan_model.prediction_data_.predict(job_embedding)
#    return cluster_label[0]

def predict_cluster_hdbscan(search_job, tokenizer, model, hdbscan_model):
    job_embedding = encode_with_bert([search_job], tokenizer, model).reshape(1, -1)
    cluster_label, strength = hdbscan.approximate_predict(hdbscan_model, job_embedding)
    print(cluster_label[0] + 1)
    return cluster_label[0] + 1

def get_skills_for_cluster(cluster_label):
    same_cluster_skills = df[df['cluster_bert_hdbscan'] == cluster_label]['job_skills'].tolist()
    concatenated_skills = ','.join(same_cluster_skills)
    skills_list = concatenated_skills.split(',')
    skills_counter = Counter(skills_list)
    most_common_skills = [{"skill": skill, "count": count} for skill, count in skills_counter.most_common(10)]
    return most_common_skills

@app.route('/recommend-skills', methods=['POST'])
def recommend_skills():
    data = request.json
    job_title = data['jobTitle']
    cluster_label = predict_cluster_hdbscan(job_title, tokenizer, model, hdbscan_model_jobs)
    skills = get_skills_for_cluster(cluster_label)
    return jsonify({'skills': skills})


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=3001, debug=True)
