import json
from flask import Flask, request
from flask_cors import CORS
import os
# لا نحتاج لاستيراد pickle/tensorflow هنا. يتم تحميل النموذج داخل الدالة.

app = Flask(__name__)
# السماح لصفحة HTML (التي قد تعمل على رابط مختلف بعد النشر) بالوصول إلى هذا الخادم
CORS(app)

# --- 1. إعداد وتحميل النموذج (اجعليه بسيطاً قدر الإمكان) ---
# يمكنك إضافة كود تحميل النموذج هنا أو داخل دالة get_ai_prediction
# مثال:
# try:
#     # تحميل النموذج الفعلي الخاص بك (مثلاً نموذج TensorFlow أو PyTorch)
#     LOADED_MODEL = load_your_model('ai_model.h5')
#     print("تم تحميل نموذج الذكاء الاصطناعي بنجاح.")
# except Exception as e:
#     print(f"فشل تحميل النموذج: {e}")
#     LOADED_MODEL = None # تعيينه إلى None إذا فشل التحميل

# --- 2. دالة تشغيل النموذج ---
def get_ai_prediction(input_text):
    """
    هذه الدالة تستقبل نص المستخدم وتُعيد رداً من النموذج.
    """
    if not input_text:
        return "من فضلك أدخلي نصاً أولاً."

    # **=======================================================**
    # ** هنا يجب أن تضعي كود نموذجك الفعلي!**
    # **=======================================================**
    
    # مثال بسيط للاختبار (يجب استبداله):
    # if LOADED_MODEL:
    #     # 1. تجهيز المدخل
    #     processed_input = preprocess(input_text)
    #     # 2. التنبؤ
    #     prediction = LOADED_MODEL.predict(processed_input)
    #     # 3. معالجة المخرج
    #     ai_response = postprocess(prediction)
    #     return ai_response
    # else:
    #     return "عذراً، النموذج غير متوفر حالياً."

    # الرد الافتراضي الحالي (للتأكد من عمل الخادم):
    return f"الذكاء الاصطناعي يرد على سؤالك: '{input_text}' (تم تحديث الخادم بنجاح)"
    # **=======================================================**


# --- 3. نقطة API للرد على الويب ---
@app.route('/ask_ai', methods=['POST'])
def ask_ai():
    # التأكد من استقبال البيانات بصيغة JSON
    try:
        data = request.get_json()
        user_input = data.get('user_text', '')

        # استدعاء دالة النموذج
        ai_response = get_ai_prediction(user_input)

        # إرجاع الرد بصيغة JSON باستخدام مكتبة json القياسية
        # نستخدم os.environ للحصول على منفذ (Port) ديناميكي عند النشر
        return app.response_class(
            response=json.dumps({'response': ai_response}),
            status=200,
            mimetype='application/json'
        )
    except Exception as e:
        return app.response_class(
            response=json.dumps({'response': f'حدث خطأ في الخادم: {e}'}),
            status=500,
            mimetype='application/json'
        )

if __name__ == '__main__':
    # عند التشغيل محلياً: استخدمي المنفذ 5000
    print("جاري تشغيل خادم Flask على http://127.0.0.1:5000")
    app.run(debug=True, port=5000)