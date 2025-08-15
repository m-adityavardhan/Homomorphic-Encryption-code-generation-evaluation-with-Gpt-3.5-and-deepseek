import pandas as pd
import numpy as np
print ("Hello Capstone Project Course")
import requests
from bs4 import BeautifulSoup
URL = 'https://en.wikipedia.org/wiki/List_of_postal_codes_of_Canada:_M'
page = requests.get(URL)
soup = BeautifulSoup(page.content, 'html.parser')
table = soup.find('tbody')
rows = table.select('tr')
row_list = []
for tr in rows:
    td = tr.find_all('td')
    row = [i.text for i in td]
    row_list.append(row)
df = pd.DataFrame(row_list, columns=['PostalCode','Borough','Neighbourhood'])
df.head()
<jupyter_output>
<empty_output>
<jupyter_text>
Clean Dataframe
<jupyter_code>
indexNames = df[df['Borough'] == 'Not assigned'].index
df.drop(indexNames , inplace=True)
df.reset_index(drop=True, inplace=True)
df.loc[df['Neighbourhood'] == 'Not assigned', 'Neighbourhood'] = df['Borough']
df.head()
df.shape
<jupyter_output>
<empty_output>
<jupyter_text>
So there are 103 unique postal codes in the dataset now.   Segmenting and Clustering Neighborhoods in Toronto - Part 2 Get Latitude & Longitude Coordinates
<jupyter_code>
geo_data = pd.read_csv('http://cocl.us/Geospatial_data')
geo_data.rename(columns={'Postal Code': 'PostalCode'}, inplace=True)
merged_data = pd.merge(df, geo_data, on='PostalCode')
merged_data.head()
<jupyter_output>
<empty_output>
<jupyter_text>
Segementing and clustering neighborhoods in Toronto - Part 3 Explore and cluster the neighborhoods in Toronto. Let's simplify the problem by focusing on Boroughs containing the word "Toronto".
<jupyter_code>
toronto_boroughs = merged_data[merged_data['Borough'].str.contains('Toronto')].reset_index(drop=True)
toronto_boroughs.head()
address = 'Toronto, Canada'
geolocator = Nominatim(user_agent="ny_explorer")
location = geolocator.geocode(address)
latitude = location.latitude
longitude = location.longitude
print('The coordinates of Toronto are {}, {}.'.format(latitude, longitude))
map_toronto = folium.Map(location=[latitude, longitude], zoom_start=11)
for lat, lng, label in zip(toronto_boroughs['Latitude'], toronto_boroughs['Longitude