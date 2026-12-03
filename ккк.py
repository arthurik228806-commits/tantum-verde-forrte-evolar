for text in parsed_text:
    if "£" in text:
        price_text = text.split('</p>')
        for price in price_text:
            if "£" in price:
                prices.append(price[1:])

# print(prices)

names = []

parsed_text = html.split('<h3>')

for text in parsed_text:
    if 'title="' in text:
        name = text.split('title="')[1].split('"')[0]
        names.append(name)

with open("books.txt", "w", encoding="utf-8") as books_file:

    for i in range(len(names)):
        name = names[i].replace('&#39;', '')
        books_file.write(f'{name}|{prices[i][1:]}\n')
