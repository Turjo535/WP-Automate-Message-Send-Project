import time

from django.shortcuts import render
from django.http import HttpResponse
from .send_automate_msg import send_automate_msg
# Create your views here.

# def send_message_view(request):
#     if request.method == 'GET':
#         members = [
#     {"name": "তানজির অনিক", "phone": "+8801575731854"},
#     {"name": "Sheikh Habib Hasan", "phone": "+8801843144609"},
#     {"name": "বাসুদেব বিশ্বাস", "phone": "+8801743785107"},
#     {"name": "ফাহিম ফেরদৌস লিমন", "phone": "+8801909711967"},
#     {"name": "সাম্য ঋদ্ধ", "phone": "+8801712887418"},
#     {"name": "আলমগীর ইসলাম লাবলু", "phone": "+8801711787090"},
#     {"name": "Badhan Saha Surjo", "phone": "+8801746075582"},
#     {"name": "Ahnaf Tahmid", "phone": "+8801977380512"},
#     {"name": "GOPI NARAYAN SARDAR", "phone": "+8801345988598"},
#     {"name": "সালিম সাদমান অহন", "phone": "+8801906587660"},
#     {"name": "Md Al Farabe", "phone": "+8801626241186"},
#     {"name": "Sagor Roy Hridoy", "phone": "+8801778213984"},
#     {"name": "Nahidul Islam", "phone": "+8801409370342"},
#     {"name": "মো. আব্দুল্লাহ মোল্যা", "phone": "+8801633931818"},
#     {"name": "আজিজুল খন আরমান", "phone": "+8801306901110"},
#     {"name": "মামুনুর রশীদ", "phone": "+8801903109758"},
#     {"name": "avik roy chowdhury", "phone": "+8801735981571"},
#     {"name": "Priyo Kundu", "phone": "+8801400624400"},
#     {"name": "Md Sajibur Rahman", "phone": "+8801718768245"},
#     {"name": "মো. মাহমুদ-উল-ইসলাম", "phone": "+8801710369398"},
#     {"name": "Firoz Ahmed", "phone": "+8801641527888"},
#     {"name": "আনোয়ার সাদাত", "phone": "+8801310639183"},
#     {"name": "Mahedi Hasan", "phone": "+8801725754375"},
#     {"name": "মোঃ রাকিবুল ইসলাম", "phone": "+8801793178992"},
#     {"name": "Wahid Abrar Abir", "phone": "+8801989326332"}
# ]

# # আপনার দেওয়া মেসেজ টেমপ্লেট
#         message_template = """সুধী {name},

# বিপ্লবী শুভেচ্ছা জানবেন। ✊

# নেটওয়ার্ক ফর পিপলস অ্যাকশন (NPA)-এর আদর্শ ও লক্ষ্যের প্রতি একাত্মতা প্রকাশ করে সদস্য হওয়ার জন্য ফরম পূরণ করায় আপনাকে আন্তরিক ধন্যবাদ জানাই। সাম্য ও ন্যায়বিচারের এই লড়াইয়ে আপনার অংশগ্রহণ আমাদের জন্য অত্যন্ত অনুপ্রেরণার।

# অনিবার্য কিছু কারণে আপনার সাথে যোগাযোগ করতে কিছুটা বিলম্ব হওয়ায় আমরা আন্তরিকভাবে দুঃখপ্রকাশ করছি। আশা করি, আমাদের এই অনিচ্ছাকৃত দেরিটুকু আপনি ক্ষমাসুন্দর দৃষ্টিতে দেখবেন।

# আসন্ন পবিত্র ঈদুল ফিতর উপলক্ষে আমরা এনপিএ-র পক্ষ থেকে একটি ঘরোয়া 'ঈদ আড্ডা ও বিশেষ মতবিনিময়' সভার আয়োজন করতে যাচ্ছি। বিশেষ করে বৃহত্তর খুলনা জেলায় আমাদের ভবিষ্যৎ কার্যক্রম ও সাংগঠনিক পরিকল্পনা নিয়ে আপনার মূল্যবান মতামত ও দিকনির্দেশনা গ্রহণ করাই আমাদের এই আড্ডার মূল লক্ষ্য।

# আপনার উপস্থিতি আমাদের এই আয়োজনকে সার্থক করবে।

# আয়োজনের বিস্তারিত:
# স্থান: ৭ নাম্বার ঘাট, খুলনা।
# সময়: বিকেল ৪:০০ টা।
# তারিখ: ২৩ শে মার্চ, ২০২৬

# উক্ত আড্ডা ও ভবিষ্যৎ কার্যক্রমের নিয়মিত আপডেট পেতে আমাদের হোয়াটসঅ্যাপ গ্রুপে যুক্ত হওয়ার জন্য আপনাকে বিশেষভাবে অনুরোধ করছি।

# 👉 জয়েন করার লিংক: https://chat.whatsapp.com/LPSbz6OVTwE028aWu4EVGj?mode=gi_t

# আমাদের আদর্শ ও লক্ষ্য সম্পর্কে আরও বিস্তারিত জানতে ভিজিট করুন: https://ournpa.org/

# প্রয়োজনে সরাসরি যোগাযোগ করতে পারেন: ০১৭৫১০১৭৪১২

# সাম্য ও ন্যায়বিচারের পথে লড়াই চলুক একসাথে।

# শুভেচ্ছান্তে,
# তূর্য রহমান
# সদস্য, নেটওয়ার্ক ফর পিপলস অ্যাকশন (NPA)"""


#         for member in members:
#             try:

#                 personalized_message = message_template.format(name=member["name"])
        
#                 send_automate_msg(member["phone"], personalized_message, 2, 0)
        
#                 print(f"মেসেজ সফলভাবে পাঠানো হয়েছে: {member['name']}")
#                 time.sleep(30)
        
#             except Exception as e:
#                 print(f"{member['name']} কে মেসেজ পাঠানো সম্ভব হয়নি। ভুল: {e}")

#         # print("সব সদস্যকে মেসেজ পাঠানোর প্রক্রিয়া সম্পন্ন হয়েছে।")
#         # phone_number = '+8801751017412'
#         # message = 'test message 10'
#         # time_hour = 2
#         # time_minute = 0
        
#         # send_automate_msg(phone_number, message, time_hour, time_minute)
    
#     return HttpResponse("Message scheduled to be sent.")



from django.shortcuts import render
import urllib.parse

def whatsapp_dashboard(request):
    """
    Renders the main composer (GET) and processes the 
    data to generate the send list (POST).
    """
    if request.method == "POST":
        # 1. Retrieve data from the Tailwind form
        raw_phones = request.POST.get('phone_numbers', '')
        raw_names = request.POST.get('names', '')
        base_message = request.POST.get('message', '')

        # 2. Clean and Split data (Remove empty lines and whitespace)
        # We split by lines and filter out any completely empty entries
        phone_list = [p.strip() for p in raw_phones.splitlines() if p.strip()]
        name_list = [n.strip() for n in raw_names.splitlines() if n.strip()]

        # 3. Enforce the 20-number safety limit on the backend
        # Even if JS is bypassed, the server protects the account
        phone_list = phone_list[:20]

        success_count = 0
        fail_count = 0
        contacts_to_send = []

        for i, phone in enumerate(phone_list):
            print(f"Processing phone: {phone}",i)
            current_name = name_list[i] if i < len(name_list) else ""
            
            personalized_msg = base_message.replace("{name}", current_name)
            encoded_msg = urllib.parse.quote(personalized_msg)
            chk=send_automate_msg(phone, personalized_msg, 2, 0)
            if chk:
                success_count += 1
            else:
                fail_count += 1
            contacts_to_send.append({
                'name': current_name,
                'phone': phone,
                'message_preview': personalized_msg,
                'status': 'Success' if chk else 'Failed',
                'wa_url': f"https://wa.me/{phone.replace('+', '')}?text={encoded_msg}"
            })

            if i < len(phone_list) - 1:
                time.sleep(2)

        # send_automate_msg()
        context = {
            'contacts': contacts_to_send,
            'total_count': len(contacts_to_send),
            'success_count': success_count,
            'fail_count': fail_count
        }
        return render(request, 'send_list.html', context)

    # If GET request, just show the composer
    return render(request, 'send_whatsapp.html')