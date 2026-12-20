meme_dict = {
            "КРИНЖ": "Что-то очень странное или стыдное",
            "ЛОЛ": "Что-то очень смешное"
            }
for i in range(5):
  word = input().upper()
  if word in meme_dict:
    print('Такого слова нет')
    meme_dict[word] = input().capitalize()
    print(meme_dict)
