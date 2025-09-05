import requests   #? request for web
from bs4 import BeautifulSoup #? parsing-> to convert byte code 
import csv


date = input("please enter date ")
page = requests.get(f"https://www.yallakora.com/match-center?date={date}")
match_list = []

def main(page) :

    
    source_code = page.content
    soup = BeautifulSoup(source_code,"lxml") #? parser ->,"lxml"   
    
    championships =soup.find_all("div",{'class' : 'matchCard'}) 
    
    def get_match_info(championships):
    
        championship_title = championships.contents[1].find("h2").text.strip() 
        all_matches = championships.contents[3].find_all('div',{'class':'item future liItem'})
        num_matches = len(all_matches)
        for i in range(num_matches):
            # * get teams data 
            teamA = all_matches[i].find('div',{'class' :'teamA' }).text.strip() 
            teamB = all_matches[i].find('div',{'class' :'teamB' }).text.strip()
            
            #*  get score data
            all_matches_score = all_matches[i].find('div',{'class' :'MResult' }).find_all('span',{'class':'score'})  
            score = f"{all_matches_score[0].text.strip()} - {all_matches_score[1].text.strip()}"
            #* get match time

            match_time =  all_matches[i].find('div',{'class' :'MResult' }).find('span',{'class':'time'}).text.strip()

           
        match_list.append({
                  "Name of chamion" : championship_title ,
                  "Team 1" : teamA ,
                  "Team 2" : teamB ,
                  "Time" : match_time ,
                  "Score" : score 

            })

    for i in range(len(championships)):
        get_match_info(championships[i])
    
    keys = match_list[0].keys()
            
    with open('D:/Python/Yallakora.csv','w') as output_File :
       _Dict_Writer_ = csv.DictWriter(output_File ,keys)  #* DictWriter -> Object of Class 
       _Dict_Writer_.writeheader  #* To Write header 
       _Dict_Writer_.writerows(match_list)

    print(" DONE! ")


       
main(page)