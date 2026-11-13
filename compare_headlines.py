from PIL import Image

user_img = Image.open('C:/Users/USER/.gemini/antigravity/brain/30729824-f6d2-46cc-bb5e-9eb202812bee/.user_uploaded/media_1794601003667_0703e26a.png')
print('User image size:', user_img.size)

ref_img = Image.open('ref_hero_headline_hi.png')
print('Reference crop size:', ref_img.size)

# Let's save user image alongside reference crop for easy comparison
user_img.save('user_uploaded_headline.png')

