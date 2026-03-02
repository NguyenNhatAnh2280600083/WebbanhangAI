from flask import Flask, request, jsonify
import pandas as pd
import pickle
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

# Load mô hình
with open("recommendation_model.pkl", "rb") as f:
    model = pickle.load(f)

df = model["products"]
cosine_sim = model["cosine_sim"]
indices = pd.Series(df.index, index=df['Id'])
df_name_to_id = pd.Series(df['Id'].values, index=df['Name'].str.lower())

# Hàm chuẩn hóa tên sản phẩm
def normalize_text(text):
    return str(text).strip().lower()

# Hàm gợi ý theo ID
def recommend(product_id, top_n=5):
    idx = indices[product_id]
    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)[1:top_n+1]
    product_indices = [i[0] for i in sim_scores]
    return df.iloc[product_indices][["Id", "Name", "Price", "Photo"]]

@app.route("/recommend-by-name", methods=["POST"])
def recommend_by_name():
    try:
        data = request.get_json()
        raw_name = data.get("name", "")
        normalized = normalize_text(raw_name)

        if normalized not in df_name_to_id:
            return jsonify({"error": "Tên sản phẩm không tồn tại trong hệ thống."}), 404

        product_id = df_name_to_id[normalized]
        result = recommend(product_id)
        return jsonify(result.to_dict(orient="records"))

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
