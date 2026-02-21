from bs4 import BeautifulSoup
import requests

def laliga():
    base_url = "https://www.varzesh3.com/football/league/2/%D9%84%D8%A7%D9%84%DB%8C%DA%AF%D8%A7-%D8%A7%D8%B3%D9%BE%D8%A7%D9%86%DB%8C%D8%A7"
    respons = requests.get(base_url)

    if respons.status_code == 200:
        html = respons.text
        soup = BeautifulSoup(html, "html.parser")

        teams = soup.select("a.v378zum5.v31nhvcw1.v36s0dn4 span")
        
        for team in teams:
            print(team.get_text())
    else:
        print("Request failed")

def premier_league():
    base_url = "https://www.varzesh3.com/football/league/3/%D9%84%DB%8C%DA%AF-%D8%A8%D8%B1%D8%AA%D8%B1-%D8%A7%D9%86%DA%AF%D9%84%DB%8C%D8%B3"
    respons = requests.get(base_url)

    if respons.status_code == 200:
        html = respons.text
        soup = BeautifulSoup(html, "html.parser")

        teams = soup.select("a.v378zum5.v31nhvcw1.v36s0dn4 span")
        
        for team in teams:
            print(team.get_text())
    else:
        print("Request failed")

def serie_a():
    base_url = "https://www.varzesh3.com/football/league/5/%D9%84%DB%8C%DA%AF-%DB%8C%DA%A9-%D9%81%D8%B1%D8%A7%D9%86%D8%B3%D9%87"
    respons = requests.get(base_url)

    if respons.status_code == 200:
        html = respons.text
        soup = BeautifulSoup(html, "html.parser")

        teams = soup.select("a.v378zum5.v31nhvcw1.v36s0dn4 span")
        
        for team in teams:
            print(team.get_text())
    else:
        print("Request failed")

def ligue_1():
    base_url = "https://www.varzesh3.com/football/league/5/%D9%84%DB%8C%DA%AF-%DB%8C%DA%A9-%D9%81%D8%B1%D8%A7%D9%86%D8%B3%D9%87"
    respons = requests.get(base_url)

    if respons.status_code == 200:
        html = respons.text
        soup = BeautifulSoup(html, "html.parser")

        teams = soup.select("a.v378zum5.v31nhvcw1.v36s0dn4 span")
        
        for team in teams:
            print(team.get_text())
    else:
        print("Request failed")

def bundesliga():
    base_url = "https://www.varzesh3.com/football/league/1/%D8%A8%D9%88%D9%86%D8%AF%D8%B3%D9%84%DB%8C%DA%AF%D8%A7-%D8%A7%D9%93%D9%84%D9%85%D8%A7%D9%86"
    respons = requests.get(base_url)

    if respons.status_code == 200:
        html = respons.text
        soup = BeautifulSoup(html, "html.parser")

        teams = soup.select("a.v378zum5.v31nhvcw1.v36s0dn4 span")
        
        for team in teams:
            print(team.get_text())
    else:
        print("Request failed")

def champions_League():
    base_url = "https://www.varzesh3.com/football/league/25/%D9%84%DB%8C%DA%AF-%D9%82%D9%87%D8%B1%D9%85%D8%A7%D9%86%D8%A7%D9%86-%D8%A7%D8%B1%D9%88%D9%BE%D8%A7"
    respons = requests.get(base_url)

    if respons.status_code == 200:
        html = respons.text
        soup = BeautifulSoup(html, "html.parser")

        teams = soup.select("a.v378zum5.v31nhvcw1.v36s0dn4 span")
        
        for team in teams:
            print(team.get_text())
    else:
        print("Request failed")

def europa_League():
    base_url = "https://www.varzesh3.com/football/league/29/%D9%84%DB%8C%DA%AF-%D8%A7%D8%B1%D9%88%D9%BE%D8%A7"
    respons = requests.get(base_url)

    if respons.status_code == 200:
        html = respons.text
        soup = BeautifulSoup(html, "html.parser")

        teams = soup.select("a.v378zum5.v31nhvcw1.v36s0dn4 span")
        
        for team in teams:
            print(team.get_text())
    else:
        print("Request failed")

print ("Europa League, Champions League, Bundesliga, Ligue 1, Serie A, Premier League, Laliga")
user = input ("Enter the turget team: ")

if user == "laliga".upper:
    laliga()

elif user == "premier_league".upper or "premier league".upper:
    premier_league()

elif user == "serie_a".upper or "serie a".upper:
    serie_a()

elif user == "ligue_1" or "ligue 1":
    ligue_1()

elif user == "bundesliga".upper:
    bundesliga()

elif user == "champions league" or "champions_league":
    champions_League()

elif user == "europa_league" or "europa league":
    europa_League()

else:
    print ("team not found")