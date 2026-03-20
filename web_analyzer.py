import matplotlib.pyplot as plt
import requests
import re
from bs4 import BeautifulSoup

url = "https://en.wikipedia.org/wiki/University_of_Calgary"

headers = {
    "User-Agent":"lab07-web-analyzer"
}

try:
    response = requests.get(url, headers=headers)
    response.raise_for_status() # Ensures if the request was successful
    soup = BeautifulSoup(response.text, 'html.parser')
    print(f"Successfully fetched content from {url}")
except Exception as e:
    print(f"Error fetching content: {e}")

# print(soup.prettify())

headings = soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6'])
print("Number of headings:", len(headings))

links = soup.find_all('a')
print("Number of links:", len(links))

paragraphs = soup.find_all('p')
print("Number of paragraphs:", len(paragraphs))

text = soup.get_text()

text = text.lower()

words = re.findall(r'\b\w+\b', text)

word_counts = {}

for word in words:
    if word in word_counts:
        word_counts[word] += 1
    else:
        word_counts[word] = 1

top_words = sorted(word_counts.items(), key=lambda x: x[1], reverse=True)[:5]

print("Top 5 most frequent words:")
for word, count in top_words:
    print(f"{word}: {count}")

keyword = input("\nEnter a keyword to search: ")
keyword = keyword.lower()

count = words.count(keyword)

print(f"The keyword '{keyword}' appears {count} times in the webpage.")

longest_paragraph = ""
max_word_count = 0

for p in paragraphs:
    text = p.get_text().strip()
    
    words_in_p = re.findall(r'\b\w+\b', text)
    word_count = len(words_in_p)
    
    if word_count >= 5:
        if word_count > max_word_count:
            max_word_count = word_count
            longest_paragraph = text

print("\n--- Longest Paragraph ---")
print(f"Word count: {max_word_count}")
print(longest_paragraph)

len(headings)
len(links)
len(paragraphs)

headings_count = len(headings)
links_count = len(links)
paragraphs_count = len(paragraphs)

labels = ['Headings', 'Links', 'Paragraphs']
values = [headings_count, links_count, paragraphs_count]

plt.bar(labels, values)
plt.title('Group 7') 
plt.ylabel('Count')
plt.show()