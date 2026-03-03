import shap

def generate_shap_values(model, feature_vector):
    explainer = shap.Explainer(model)
    shap_values = explainer(feature_vector)
    return shap_values.values, shap_values.base_values[0]