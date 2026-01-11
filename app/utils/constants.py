"""
Constants for medical test normalization and reference ranges
Contains standard test names, units, and normal ranges
"""

from typing import Dict, Any

# Standard test name mappings (handles OCR errors and variations)
TEST_NAME_MAPPING = {
    # Hemoglobin variations
    "hemoglobin": "Hemoglobin",
    "haemoglobin": "Hemoglobin",
    "hb": "Hemoglobin",
    "hemglobin": "Hemoglobin",  # OCR error
    "hemog1obin": "Hemoglobin",  # OCR error
    "hemo globin": "Hemoglobin",
    
    # White Blood Cell variations
    "wbc": "White Blood Cells",
    "white blood cells": "White Blood Cells",
    "white blood cell": "White Blood Cells",
    "white blood cell count": "White Blood Cells",
    "leucocyte": "White Blood Cells",
    "leukocyte": "White Blood Cells",
    "wbc count": "White Blood Cells",
    
    # Red Blood Cell variations
    "rbc": "Red Blood Cells",
    "red blood cells": "Red Blood Cells",
    "red blood cell": "Red Blood Cells",
    "red blood cell count": "Red Blood Cells",
    "rbc count": "Red Blood Cells",
    "erythrocyte": "Red Blood Cells",
    
    # Platelet variations
    "platelet": "Platelets",
    "platelets": "Platelets",
    "platelet count": "Platelets",
    "plt": "Platelets",
    
    # Glucose variations
    "glucose": "Glucose",
    "blood glucose": "Glucose",
    "blood sugar": "Glucose",
    "fasting glucose": "Fasting Glucose",
    "fasting blood sugar": "Fasting Glucose",
    "fbs": "Fasting Glucose",
    "random glucose": "Random Glucose",
    "rbs": "Random Glucose",
    
    # Cholesterol variations
    "cholesterol": "Total Cholesterol",
    "total cholesterol": "Total Cholesterol",
    "chol": "Total Cholesterol",
    "hdl": "HDL Cholesterol",
    "hdl cholesterol": "HDL Cholesterol",
    "ldl": "LDL Cholesterol",
    "ldl cholesterol": "LDL Cholesterol",
    "triglycerides": "Triglycerides",
    "tg": "Triglycerides",
    
    # Liver Function Tests
    "sgot": "SGOT",
    "ast": "SGOT",
    "aspartate aminotransferase": "SGOT",
    "sgpt": "SGPT",
    "alt": "SGPT",
    "alanine aminotransferase": "SGPT",
    "bilirubin": "Total Bilirubin",
    "total bilirubin": "Total Bilirubin",
    
    # Kidney Function Tests
    "creatinine": "Creatinine",
    "serum creatinine": "Creatinine",
    "blood urea": "Blood Urea",
    "urea": "Blood Urea",
    "bun": "Blood Urea Nitrogen",
    "blood urea nitrogen": "Blood Urea Nitrogen",
    
    # Thyroid
    "tsh": "TSH",
    "thyroid stimulating hormone": "TSH",
    "t3": "T3",
    "t4": "T4",
    "free t3": "Free T3",
    "free t4": "Free T4",
    
    # Electrolytes
    "sodium": "Sodium",
    "na": "Sodium",
    "potassium": "Potassium",
    "k": "Potassium",
    "calcium": "Calcium",
    "ca": "Calcium",
    
    # HbA1c
    "hba1c": "HbA1c",
    "glycated hemoglobin": "HbA1c",
    "glycosylated hemoglobin": "HbA1c",
}

# Unit standardization
UNIT_MAPPING = {
    # Hemoglobin units
    "g/dl": "g/dL",
    "gm/dl": "g/dL",
    "g/l": "g/L",
    "gm/l": "g/L",
    
    # WBC units
    "/ul": "/µL",
    "/cumm": "/µL",
    "cells/ul": "/µL",
    "cells/µl": "/µL",
    "/mm3": "/µL",
    "x10^3/ul": "×10³/µL",
    "x10^9/l": "×10⁹/L",
    
    # Glucose units
    "mg/dl": "mg/dL",
    "mmol/l": "mmol/L",
    
    # Percentage
    "percent": "%",
    "pct": "%",
    
    # International Units
    "u/l": "U/L",
    "iu/l": "IU/L",
    "miu/l": "mIU/L",
    
    # Other
    "meq/l": "mEq/L",
    "ng/ml": "ng/mL",
    "ug/dl": "µg/dL",
}

# Reference ranges for common tests (normal adult ranges)
REFERENCE_RANGES: Dict[str, Dict[str, Any]] = {
    "Hemoglobin": {
        "g/dL": {"male": {"low": 13.5, "high": 17.5}, "female": {"low": 12.0, "high": 15.5}, "default": {"low": 12.0, "high": 17.5}},
        "g/L": {"male": {"low": 135, "high": 175}, "female": {"low": 120, "high": 155}, "default": {"low": 120, "high": 175}},
    },
    "White Blood Cells": {
        "/µL": {"default": {"low": 4000, "high": 11000}},
        "×10³/µL": {"default": {"low": 4.0, "high": 11.0}},
        "×10⁹/L": {"default": {"low": 4.0, "high": 11.0}},
    },
    "Red Blood Cells": {
        "/µL": {"male": {"low": 4500000, "high": 5500000}, "female": {"low": 4000000, "high": 5000000}, "default": {"low": 4000000, "high": 5500000}},
        "×10⁶/µL": {"male": {"low": 4.5, "high": 5.5}, "female": {"low": 4.0, "high": 5.0}, "default": {"low": 4.0, "high": 5.5}},
    },
    "Platelets": {
        "/µL": {"default": {"low": 150000, "high": 450000}},
        "×10³/µL": {"default": {"low": 150, "high": 450}},
    },
    "Glucose": {
        "mg/dL": {"default": {"low": 70, "high": 100}},
        "mmol/L": {"default": {"low": 3.9, "high": 5.6}},
    },
    "Fasting Glucose": {
        "mg/dL": {"default": {"low": 70, "high": 100}},
        "mmol/L": {"default": {"low": 3.9, "high": 5.6}},
    },
    "Random Glucose": {
        "mg/dL": {"default": {"low": 70, "high": 140}},
        "mmol/L": {"default": {"low": 3.9, "high": 7.8}},
    },
    "Total Cholesterol": {
        "mg/dL": {"default": {"low": 0, "high": 200}},
        "mmol/L": {"default": {"low": 0, "high": 5.2}},
    },
    "HDL Cholesterol": {
        "mg/dL": {"male": {"low": 40, "high": 999}, "female": {"low": 50, "high": 999}, "default": {"low": 40, "high": 999}},
        "mmol/L": {"male": {"low": 1.0, "high": 999}, "female": {"low": 1.3, "high": 999}, "default": {"low": 1.0, "high": 999}},
    },
    "LDL Cholesterol": {
        "mg/dL": {"default": {"low": 0, "high": 100}},
        "mmol/L": {"default": {"low": 0, "high": 2.6}},
    },
    "Triglycerides": {
        "mg/dL": {"default": {"low": 0, "high": 150}},
        "mmol/L": {"default": {"low": 0, "high": 1.7}},
    },
    "SGOT": {
        "U/L": {"default": {"low": 0, "high": 40}},
    },
    "SGPT": {
        "U/L": {"default": {"low": 0, "high": 41}},
    },
    "Total Bilirubin": {
        "mg/dL": {"default": {"low": 0.1, "high": 1.2}},
        "µmol/L": {"default": {"low": 1.7, "high": 20.5}},
    },
    "Creatinine": {
        "mg/dL": {"male": {"low": 0.7, "high": 1.3}, "female": {"low": 0.6, "high": 1.1}, "default": {"low": 0.6, "high": 1.3}},
        "µmol/L": {"male": {"low": 62, "high": 115}, "female": {"low": 53, "high": 97}, "default": {"low": 53, "high": 115}},
    },
    "Blood Urea": {
        "mg/dL": {"default": {"low": 7, "high": 20}},
        "mmol/L": {"default": {"low": 2.5, "high": 7.1}},
    },
    "Blood Urea Nitrogen": {
        "mg/dL": {"default": {"low": 7, "high": 20}},
        "mmol/L": {"default": {"low": 2.5, "high": 7.1}},
    },
    "TSH": {
        "mIU/L": {"default": {"low": 0.4, "high": 4.0}},
        "µIU/mL": {"default": {"low": 0.4, "high": 4.0}},
    },
    "T3": {
        "ng/dL": {"default": {"low": 80, "high": 200}},
        "nmol/L": {"default": {"low": 1.2, "high": 3.1}},
    },
    "T4": {
        "µg/dL": {"default": {"low": 5.0, "high": 12.0}},
        "nmol/L": {"default": {"low": 64, "high": 154}},
    },
    "Free T3": {
        "pg/mL": {"default": {"low": 2.0, "high": 4.4}},
        "pmol/L": {"default": {"low": 3.1, "high": 6.8}},
    },
    "Free T4": {
        "ng/dL": {"default": {"low": 0.8, "high": 1.8}},
        "pmol/L": {"default": {"low": 10, "high": 23}},
    },
    "Sodium": {
        "mEq/L": {"default": {"low": 136, "high": 145}},
        "mmol/L": {"default": {"low": 136, "high": 145}},
    },
    "Potassium": {
        "mEq/L": {"default": {"low": 3.5, "high": 5.0}},
        "mmol/L": {"default": {"low": 3.5, "high": 5.0}},
    },
    "Calcium": {
        "mg/dL": {"default": {"low": 8.5, "high": 10.5}},
        "mmol/L": {"default": {"low": 2.1, "high": 2.6}},
    },
    "HbA1c": {
        "%": {"default": {"low": 4.0, "high": 5.6}},
    },
}

# Patient-friendly explanations for abnormal values
TEST_EXPLANATIONS = {
    "Hemoglobin": {
        "low": "Low hemoglobin may indicate anemia, which can cause fatigue and weakness. Common causes include iron deficiency, blood loss, or nutritional deficiencies.",
        "high": "High hemoglobin may occur due to dehydration, living at high altitude, smoking, or certain lung conditions.",
        "normal": "Hemoglobin levels are normal, indicating adequate oxygen-carrying capacity in your blood.",
    },
    "White Blood Cells": {
        "low": "Low white blood cell count may indicate reduced immune function, which could be caused by viral infections, certain medications, or bone marrow issues.",
        "high": "High white blood cell count often indicates the body is fighting an infection or inflammation. It can also occur with stress or certain medications.",
        "normal": "White blood cell count is normal, indicating a healthy immune system response.",
    },
    "Red Blood Cells": {
        "low": "Low red blood cell count may indicate anemia, blood loss, or nutritional deficiencies.",
        "high": "High red blood cell count may occur with dehydration, smoking, lung disease, or living at high altitude.",
        "normal": "Red blood cell count is normal, indicating healthy blood oxygen transport.",
    },
    "Platelets": {
        "low": "Low platelet count may affect blood clotting ability and could be caused by various conditions including infections, medications, or bone marrow disorders.",
        "high": "High platelet count may occur with inflammation, iron deficiency, or certain bone marrow conditions.",
        "normal": "Platelet count is normal, indicating healthy blood clotting ability.",
    },
    "Glucose": {
        "low": "Low blood glucose may cause symptoms like shakiness, sweating, or confusion. This can occur with fasting, certain medications, or hormonal issues.",
        "high": "High blood glucose may indicate prediabetes or diabetes. This can also occur after meals or with stress.",
        "normal": "Blood glucose is in the normal range, indicating good blood sugar control.",
    },
    "Fasting Glucose": {
        "low": "Low fasting glucose may cause symptoms like shakiness or weakness and could indicate hypoglycemia.",
        "high": "High fasting glucose may indicate prediabetes (100-125 mg/dL) or diabetes (≥126 mg/dL). Lifestyle changes or medication may be recommended.",
        "normal": "Fasting glucose is normal, indicating healthy blood sugar metabolism.",
    },
    "Random Glucose": {
        "low": "Low random glucose may indicate hypoglycemia, especially if symptoms are present.",
        "high": "High random glucose may indicate diabetes, especially if consistently above 200 mg/dL with symptoms.",
        "normal": "Random glucose is in the normal range.",
    },
    "Total Cholesterol": {
        "low": "Cholesterol levels are low, which is generally not a concern unless extremely low.",
        "high": "High total cholesterol (above 200 mg/dL) may increase risk of heart disease. Dietary changes and exercise may help.",
        "normal": "Total cholesterol is in a healthy range.",
    },
    "HDL Cholesterol": {
        "low": "Low HDL (good cholesterol) may increase heart disease risk. Regular exercise and healthy fats can help raise HDL.",
        "high": "High HDL cholesterol is beneficial and protective against heart disease.",
        "normal": "HDL cholesterol is in a healthy range.",
    },
    "LDL Cholesterol": {
        "low": "LDL cholesterol is low, which is generally beneficial for heart health.",
        "high": "High LDL (bad cholesterol) may increase heart disease risk. Dietary changes, exercise, and sometimes medication are recommended.",
        "normal": "LDL cholesterol is in a healthy range.",
    },
    "Triglycerides": {
        "low": "Triglyceride levels are low, which is generally not a concern.",
        "high": "High triglycerides may increase risk of heart disease and pancreatitis. Reducing sugar and alcohol intake may help.",
        "normal": "Triglyceride levels are in a healthy range.",
    },
    "SGOT": {
        "low": "SGOT levels are low, which is not typically concerning.",
        "high": "Elevated SGOT may indicate liver stress or damage, muscle injury, or heart issues. Further evaluation may be needed.",
        "normal": "SGOT levels are normal, indicating healthy liver function.",
    },
    "SGPT": {
        "low": "SGPT levels are low, which is not typically concerning.",
        "high": "Elevated SGPT may indicate liver stress or damage. This can be caused by medications, fatty liver, or viral hepatitis.",
        "normal": "SGPT levels are normal, indicating healthy liver function.",
    },
    "Total Bilirubin": {
        "low": "Bilirubin levels are low, which is normal.",
        "high": "High bilirubin may cause jaundice (yellowing of skin/eyes) and could indicate liver problems, bile duct obstruction, or hemolysis.",
        "normal": "Bilirubin levels are normal, indicating healthy liver and bile duct function.",
    },
    "Creatinine": {
        "low": "Low creatinine is uncommon and may occur with low muscle mass or malnutrition.",
        "high": "High creatinine may indicate reduced kidney function. Dehydration or certain medications can also cause elevation.",
        "normal": "Creatinine levels are normal, indicating healthy kidney function.",
    },
    "Blood Urea": {
        "low": "Low blood urea is uncommon and may occur with malnutrition or liver disease.",
        "high": "High blood urea may indicate reduced kidney function, dehydration, or high protein intake.",
        "normal": "Blood urea levels are normal, indicating healthy kidney function.",
    },
    "Blood Urea Nitrogen": {
        "low": "Low BUN may occur with malnutrition or liver disease.",
        "high": "High BUN may indicate reduced kidney function, dehydration, or high protein diet.",
        "normal": "BUN levels are normal, indicating healthy kidney function.",
    },
    "TSH": {
        "low": "Low TSH may indicate hyperthyroidism (overactive thyroid), which can cause weight loss, anxiety, and rapid heartbeat.",
        "high": "High TSH may indicate hypothyroidism (underactive thyroid), which can cause fatigue, weight gain, and cold sensitivity.",
        "normal": "TSH levels are normal, indicating healthy thyroid function.",
    },
    "T3": {
        "low": "Low T3 may indicate hypothyroidism or other thyroid disorders.",
        "high": "High T3 may indicate hyperthyroidism or excessive thyroid hormone supplementation.",
        "normal": "T3 levels are normal, indicating healthy thyroid hormone production.",
    },
    "T4": {
        "low": "Low T4 may indicate hypothyroidism.",
        "high": "High T4 may indicate hyperthyroidism or excessive thyroid medication.",
        "normal": "T4 levels are normal.",
    },
    "Free T3": {
        "low": "Low free T3 may indicate hypothyroidism.",
        "high": "High free T3 may indicate hyperthyroidism.",
        "normal": "Free T3 levels are normal.",
    },
    "Free T4": {
        "low": "Low free T4 may indicate hypothyroidism.",
        "high": "High free T4 may indicate hyperthyroidism.",
        "normal": "Free T4 levels are normal.",
    },
    "Sodium": {
        "low": "Low sodium (hyponatremia) may cause confusion, weakness, or seizures. Causes include excessive fluid intake, diuretics, or hormonal issues.",
        "high": "High sodium (hypernatremia) may cause thirst, confusion, or seizures. Often caused by dehydration.",
        "normal": "Sodium levels are normal, indicating healthy electrolyte balance.",
    },
    "Potassium": {
        "low": "Low potassium (hypokalemia) may cause muscle weakness, cramps, or irregular heartbeat. Can be caused by diuretics or vomiting/diarrhea.",
        "high": "High potassium (hyperkalemia) may cause dangerous heart rhythm problems. Can be caused by kidney disease or certain medications.",
        "normal": "Potassium levels are normal, indicating healthy electrolyte balance.",
    },
    "Calcium": {
        "low": "Low calcium may cause muscle cramps, numbness, or bone problems. Can be related to vitamin D deficiency or parathyroid issues.",
        "high": "High calcium may cause kidney stones, bone pain, or fatigue. Can be related to parathyroid problems or excess vitamin D.",
        "normal": "Calcium levels are normal, indicating healthy bone and nerve function.",
    },
    "HbA1c": {
        "low": "HbA1c is low, which is generally not concerning unless accompanied by frequent hypoglycemia.",
        "high": "High HbA1c indicates poor blood sugar control over the past 2-3 months. Values of 5.7-6.4% suggest prediabetes, and ≥6.5% indicates diabetes.",
        "normal": "HbA1c is normal, indicating good blood sugar control over the past 2-3 months.",
    },
}

# OCR error corrections (common OCR misreads)
OCR_CORRECTIONS = {
    "hemg1obin": "hemoglobin",
    "hemog1obin": "hemoglobin",
    "hemglobin": "hemoglobin",
    "g1ucose": "glucose",
    "cho1esterol": "cholesterol",
    "p1atelets": "platelets",
    "creatin1ne": "creatinine",
    "bi1irubin": "bilirubin",
    "0": "o",  # zero to letter O
    "1": "l",  # one to letter L (context-dependent)
}