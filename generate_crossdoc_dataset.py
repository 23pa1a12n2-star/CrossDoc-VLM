import os
import json
import random
import string
import uuid
from datetime import datetime
from typing import Dict, List, Any

from faker import Faker
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

# =====================================================
# CONFIGURATION
# =====================================================

fake = Faker("en_IN")

ROOT_DIR = "crossdoc_dataset"

TRAIN_DIR = os.path.join(ROOT_DIR, "train")
VAL_DIR = os.path.join(ROOT_DIR, "validation")
TEST_DIR = os.path.join(ROOT_DIR, "test")

JSONL_FILES = {
    "train": os.path.join(ROOT_DIR, "train.jsonl"),
    "validation": os.path.join(ROOT_DIR, "validation.jsonl"),
    "test": os.path.join(ROOT_DIR, "test.jsonl")
}

for folder in [TRAIN_DIR, VAL_DIR, TEST_DIR]:
    os.makedirs(folder, exist_ok=True)

DOCUMENT_TYPES = [
    "Aadhaar",
    "PAN",
    "Passport",
    "Driving License"
]

PROMPTS = [

    "Do these documents belong to the same person?",

    "Compare all identity documents and verify whether they belong to one individual.",

    "Cross-check these identity documents.",

    "Analyze the documents and determine whether they represent the same identity.",

    "Verify the identity across these documents."
]

# =====================================================
# DOCUMENT NUMBER GENERATORS
# =====================================================

def generate_aadhaar():

    return f"{random.randint(1000,9999)} {random.randint(1000,9999)} {random.randint(1000,9999)}"


def generate_pan():

    letters = "".join(random.choices(string.ascii_uppercase,k=5))
    digits = "".join(random.choices(string.digits,k=4))
    last = random.choice(string.ascii_uppercase)

    return letters + digits + last


def generate_passport():

    return random.choice(string.ascii_uppercase) + "".join(
        random.choices(string.digits,k=7)
    )


def generate_driving_license():

    state = random.choice(
        [
            "AP",
            "TS",
            "KA",
            "TN",
            "MH"
        ]
    )

    return f"{state}{random.randint(10,99)} {random.randint(2000,2025)} {random.randint(1000000,9999999)}"


# =====================================================
# RANDOM INDIAN PROFILE
# =====================================================

def generate_profile():

    gender = random.choice(["Male","Female"])

    profile = {

        "name": fake.name().upper(),

        "dob": fake.date_of_birth(
            minimum_age=18,
            maximum_age=65
        ).strftime("%d-%m-%Y"),

        "gender": gender,

        "address": fake.address().replace("\n",", "),

        "aadhaar": generate_aadhaar(),

        "pan": generate_pan(),

        "passport": generate_passport(),

        "driving_license": generate_driving_license(),

        "face_token": str(uuid.uuid4())[:12]

    }

    return profile


# =====================================================
# OCR NAME VARIATIONS
# =====================================================

def generate_name_variation(name):

    styles = [

        lambda n: n,

        lambda n: n.title(),

        lambda n: n.replace("KUMAR","K."),

        lambda n: n.replace("PRASANNA","P."),

        lambda n: n.replace("  "," "),

        lambda n: n.replace("A","4",1),

        lambda n: n.lower(),

        lambda n: n.upper()

    ]

    return random.choice(styles)(name)


# =====================================================
# DATASET SPLIT
# =====================================================

def choose_split():

    r = random.random()

    if r < 0.70:
        return "train"

    elif r < 0.85:
        return "validation"

    return "test"


# =====================================================
# SAVE JSONL
# =====================================================

def append_jsonl(split,data):

    with open(JSONL_FILES[split],"a",encoding="utf8") as f:

        json.dump(data,f)

        f.write("\n")


# =====================================================
# EXAMPLE
# =====================================================

if __name__ == "__main__":

    profile = generate_profile()

    print(profile)
# =====================================================
# FACE AVATAR GENERATOR
# =====================================================

def generate_face_avatar(face_token: str, size=(130, 160)):

    random.seed(abs(hash(face_token)))

    img = Image.new("RGB", size, (240, 240, 240))
    draw = ImageDraw.Draw(img)

    skin = (
        random.randint(185, 235),
        random.randint(150, 205),
        random.randint(120, 170)
    )

    hair = (
        random.randint(20, 60),
        random.randint(20, 60),
        random.randint(20, 60)
    )

    shirt = (
        random.randint(50,180),
        random.randint(50,180),
        random.randint(80,255)
    )

    # Shirt
    draw.rectangle((15,115,115,160),fill=shirt)

    # Face
    draw.ellipse((32,20,98,105),fill=skin)

    # Hair
    draw.arc((28,12,102,62),180,360,fill=hair,width=10)

    # Eyes
    draw.ellipse((48,55,55,62),fill="black")
    draw.ellipse((75,55,82,62),fill="black")

    # Nose
    draw.line((65,62,62,78),fill=(90,70,70),width=2)

    # Smile
    draw.arc((52,75,78,90),0,180,fill=(130,40,40),width=2)

    random.seed()

    return img


# =====================================================
# IMAGE AUGMENTATIONS
# =====================================================

def apply_real_world_noise(image):

    if random.random() < 0.6:

        image=image.rotate(
            random.uniform(-2.5,2.5),
            fillcolor=(255,255,255)
        )

    if random.random() < 0.4:

        image=image.filter(
            ImageFilter.GaussianBlur(
                radius=random.uniform(0.4,1.1)
            )
        )

    if random.random() < 0.5:

        enhancer=ImageEnhance.Brightness(image)

        image=enhancer.enhance(
            random.uniform(0.85,1.18)
        )

    if random.random() < 0.5:

        enhancer=ImageEnhance.Contrast(image)

        image=enhancer.enhance(
            random.uniform(0.85,1.20)
        )

    return image


# =====================================================
# DOCUMENT TEMPLATE COLORS
# =====================================================

HEADER_COLORS={

    "Aadhaar":(238,120,35),

    "PAN":(25,75,155),

    "Passport":(30,45,90),

    "Driving License":(40,130,55)

}


# =====================================================
# DOCUMENT NUMBER PICKER
# =====================================================

def get_document_number(profile,doc):

    if doc=="Aadhaar":
        return profile["aadhaar"]

    if doc=="PAN":
        return profile["pan"]

    if doc=="Passport":
        return profile["passport"]

    return profile["driving_license"]


# =====================================================
# RENDER DOCUMENT
# =====================================================

def render_document(profile,doc_type,output_folder,sample_id):

    width=700
    height=430

    img=Image.new(
        "RGB",
        (width,height),
        (255,255,255)
    )

    draw=ImageDraw.Draw(img)

    # Header
    draw.rectangle(
        (0,0,width,65),
        fill=HEADER_COLORS[doc_type]
    )

    draw.text(
        (20,20),
        f"GOVERNMENT OF INDIA - {doc_type.upper()}",
        fill="white"
    )

    # Photo
    avatar=generate_face_avatar(
        profile["face_token"]
    )

    img.paste(
        avatar,
        (40,95)
    )

    # Watermark

    draw.text(
        (420,390),
        "SYNTHETIC DOCUMENT",
        fill=(200,200,200)
    )

    # Labels

    x=220

    draw.text((x,95),"Name",fill="gray")

    draw.text(
        (x,118),
        generate_name_variation(profile["name"]),
        fill="black"
    )

    draw.text((x,155),"Date of Birth",fill="gray")

    draw.text(
        (x,178),
        profile["dob"],
        fill="black"
    )

    draw.text((x,215),"Gender",fill="gray")

    draw.text(
        (x,238),
        profile["gender"],
        fill="black"
    )

    draw.text((x,275),"Address",fill="gray")

    draw.multiline_text(
        (x,298),
        profile["address"][:60],
        fill="black"
    )

    draw.text(
        (x,360),
        "Document Number",
        fill="gray"
    )

    draw.text(
        (x,385),
        get_document_number(
            profile,
            doc_type
        ),
        fill="black"
    )

    # Fake QR

    qr_x=560

    qr_y=275

    draw.rectangle(
        (qr_x,qr_y,qr_x+80,qr_y+80),
        outline="black",
        width=2
    )

    for _ in range(60):

        px=random.randint(qr_x+5,qr_x+75)

        py=random.randint(qr_y+5,qr_y+75)

        draw.rectangle(
            (px,py,px+2,py+2),
            fill="black"
        )

    # Fake Signature

    draw.arc(
        (500,345,620,395),
        0,
        180,
        fill="blue",
        width=2
    )

    img=apply_real_world_noise(img)

    filename=f"{sample_id}_{doc_type.replace(' ','_')}.jpg"

    path=os.path.join(
        output_folder,
        filename
    )

    img.save(
        path,
        quality=90
    )

    return path
# =====================================================
# ASSISTANT RESPONSE GENERATOR
# =====================================================

def build_assistant_response(is_same: bool):

    if is_same:

        return (
            "Yes. These documents belong to the same individual.\n\n"
            "Reasoning:\n"
            "- The names are consistent.\n"
            "- The dates of birth match.\n"
            "- Facial appearance is visually consistent.\n"
            "- No conflicting identity information was detected.\n\n"
            "Confidence: High."
        )

    return (
        "No. These documents do not belong to the same individual.\n\n"
        "Reasoning:\n"
        "- Identity information is inconsistent.\n"
        "- Facial appearance differs.\n"
        "- One or more personal attributes do not match.\n\n"
        "Confidence: High."
    )


# =====================================================
# BUILD CONVERSATION
# =====================================================

def build_conversation(image_paths, prompt, answer):

    user_content = []

    for img in image_paths:

        user_content.append({
            "type": "image",
            "image": img
        })

    user_content.append({

        "type": "text",

        "text": prompt

    })

    return {

        "messages": [

            {

                "role": "user",

                "content": user_content

            },

            {

                "role": "assistant",

                "content": answer

            }

        ]

    }


# =====================================================
# POSITIVE SAMPLE
# =====================================================

def generate_positive_sample(sample_number):

    profile = generate_profile()

    split = choose_split()

    output_folder = {

        "train": TRAIN_DIR,

        "validation": VAL_DIR,

        "test": TEST_DIR

    }[split]

    docs = random.sample(DOCUMENT_TYPES,3)

    image_paths=[]

    for doc in docs:

        image_paths.append(

            render_document(

                profile,

                doc,

                output_folder,

                f"{sample_number:06d}"

            )

        )

    conversation = build_conversation(

        image_paths,

        random.choice(PROMPTS),

        build_assistant_response(True)

    )

    append_jsonl(

        split,

        conversation

    )


# =====================================================
# NEGATIVE SAMPLE
# =====================================================

def generate_negative_sample(sample_number):

    profile1 = generate_profile()

    profile2 = generate_profile()

    split = choose_split()

    output_folder = {

        "train": TRAIN_DIR,

        "validation": VAL_DIR,

        "test": TEST_DIR

    }[split]

    image_paths=[]

    image_paths.append(

        render_document(

            profile1,

            "Aadhaar",

            output_folder,

            f"{sample_number:06d}_1"

        )

    )

    image_paths.append(

        render_document(

            profile2,

            "PAN",

            output_folder,

            f"{sample_number:06d}_2"

        )

    )

    image_paths.append(

        render_document(

            profile2,

            "Passport",

            output_folder,

            f"{sample_number:06d}_3"

        )

    )

    conversation = build_conversation(

        image_paths,

        random.choice(PROMPTS),

        build_assistant_response(False)

    )

    append_jsonl(

        split,

        conversation

    )


# =====================================================
# HARD NEGATIVE
# =====================================================

def generate_hard_negative(sample_number):

    profile = generate_profile()

    altered = profile.copy()

    choice = random.choice(

        [

            "name",

            "dob",

            "gender"

        ]

    )

    if choice == "name":

        altered["name"] = generate_profile()["name"]

    elif choice == "dob":

        altered["dob"] = generate_profile()["dob"]

    else:

        altered["gender"] = "Female" if profile["gender"]=="Male" else "Male"

    split = choose_split()

    output_folder = {

        "train": TRAIN_DIR,

        "validation": VAL_DIR,

        "test": TEST_DIR

    }[split]

    image_paths=[]

    image_paths.append(

        render_document(

            profile,

            "Aadhaar",

            output_folder,

            f"{sample_number:06d}_1"

        )

    )

    image_paths.append(

        render_document(

            altered,

            "Driving License",

            output_folder,

            f"{sample_number:06d}_2"

        )

    )

    conversation = build_conversation(

        image_paths,

        random.choice(PROMPTS),

        build_assistant_response(False)

    )

    append_jsonl(

        split,

        conversation

    )
# =====================================================
# DATASET GENERATOR
# =====================================================

def generate_dataset(

    total_samples=1000,

    positive_ratio=0.50,

    hard_negative_ratio=0.20

):

    print("=" * 60)
    print("CrossDoc-VLM Dataset Generator")
    print("=" * 60)

    positives = 0
    negatives = 0
    hard_negatives = 0

    for sample in range(total_samples):

        r = random.random()

        if r < positive_ratio:

            generate_positive_sample(sample)

            positives += 1

        elif r < positive_ratio + hard_negative_ratio:

            generate_hard_negative(sample)

            hard_negatives += 1

        else:

            generate_negative_sample(sample)

            negatives += 1

        if (sample + 1) % 100 == 0:

            print(f"Generated {sample+1}/{total_samples} samples")

    print("\nGeneration Complete!\n")

    print(f"Positive Samples      : {positives}")
    print(f"Negative Samples      : {negatives}")
    print(f"Hard Negative Samples : {hard_negatives}")

    print("\nDataset Location")

    print(ROOT_DIR)


# =====================================================
# DATASET STATISTICS
# =====================================================

def dataset_statistics():

    print("\nDataset Statistics")

    train_images = len(os.listdir(TRAIN_DIR))
    val_images = len(os.listdir(VAL_DIR))
    test_images = len(os.listdir(TEST_DIR))

    print("-" * 40)

    print(f"Train Images      : {train_images}")

    print(f"Validation Images : {val_images}")

    print(f"Test Images       : {test_images}")

    print("-" * 40)

    for split in JSONL_FILES:

        with open(JSONL_FILES[split], "r", encoding="utf8") as f:

            lines = len(f.readlines())

        print(f"{split}.jsonl : {lines} conversations")


# =====================================================
# VERIFY SAMPLE
# =====================================================

def preview_sample():

    print("\nPreviewing random training example...\n")

    with open(JSONL_FILES["train"], "r", encoding="utf8") as f:

        conversations = f.readlines()

    sample = json.loads(random.choice(conversations))

    print(json.dumps(sample, indent=4))


# =====================================================
# MAIN
# =====================================================

if __name__ == "__main__":

    generate_dataset(

        total_samples=3000,

        positive_ratio=0.50,

        hard_negative_ratio=0.20

    )

    dataset_statistics()

    preview_sample()
