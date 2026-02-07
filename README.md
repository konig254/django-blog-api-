# 1. ვირტუალური გარემოს აქტივაცია
source "venv/bin/activate"

# 2. პროექტის ფოლდერში გადასვლა
cd "django-blog-api"

# 3. ყველა ცვლილების ეტაპზე დაყენება Git-ში
git add .

# 4. კომიტის შექმნა
git commit -m "Initial commit with full project and README.md"

# 5. მთავარი ბრენჩის სახის შეცვლა
git branch -M main

# 6. ნებისმიერი ძველი origin-ის წაშლა (თუ არსებობს)
git remote remove origin

# 7. ახალი GitHub რეპოზიტორიის დაკავშირება
git remote add origin https://github.com/monikatavadze/django-blog-api.git

# 8. Push-ის შესრულება GitHub-ზე
git push -u origin main
