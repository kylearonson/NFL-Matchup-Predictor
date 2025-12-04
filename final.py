#Ask for team names DONE

#Look up team in data file DONE

#Calculate algorithm for team 

#Compare to opponent

#Predict Matchup


import csv
from itertools import product


print("Welcome to the NFL match up predictor! Provide a home and away team and I will predict the outcome!")


#Retrieves Data from home team
home = input("Home Team (Ex, NYJ or KC): ")

file=open("nfl_standings.csv", "r")
reader = csv.reader(file)
for line1 in reader:
    if home == line1[0]:
        #print(line)
        hdat = line1
        break

#Retrieves Data from away team
away = input("Away Team: ")
file=open("nfl_standings.csv", "r")
reader = csv.reader(file)
for line2 in reader:
    if away == line2[0]:
        #print(line)
        adat = line2
        break
 


#Calculating League PF and PA  
pfb = 0
pfw = 1000
pab = 1000
paw = 0
file=open("nfl_standings.csv", "r")
file.seek(0)
reader = csv.reader(file)
for row in reader:
    if len(str(row[0])) <= 3 and  len(str(row[0])) >=2:
#League best PF
        if  int(pfb) < int(row[7]):
            pfb = row[7]
#League worst PF
        if int(pfw) > int(row[7]):
            pfw = row[7]
#Leage best PA
        if int(pab) > int(row[8]):
            pab = row[8]
#League worst PA
        if int(paw) < int(row[8]):
            paw = row[8]

file.close()


#SOS

# Home team Strength of schedule (SOS), and division
file=open("nfl_sos.csv", "r")
reader = csv.reader(file)
for line in reader:
    if home == line[1]:
        #print(line[4])
        hsos = float(line[4])
        hdiv = line[2]   

file.close()

# Away team Strength of schedule (SOS), and division
file=open("nfl_sos.csv", "r")
file.seek(0)
reader = csv.reader(file)
for line in reader:
    if away == line[1]:
        #print(line[4])
        asos = float(line[4])
        adiv = line[2]
file.close()


#League best and worst SOS
sosb=0
sosw= 0
file=open("nfl_sos.csv", "r")
file.seek(0)
reader = csv.reader(file)
for line in reader:
    if line[0] == '1':
        sosb = line[4]
    if line[0] == '32':
        sosw = line[4]  
file.close()

#scaling win/sos
def win_scaled(file1, file2):
    with open(file1, 'r') as f1, open(file2, 'r') as f2:
        reader1 = csv.reader(f1)
        reader2 = csv.reader(f2)
        winb = 0
        winw = 1000
        pdfb = 0 
        pdfw = 0
        for row1, row2 in product(reader1, reader2):
            if row1[0] == row2[1] and len(str(row1[0])) >= 2:
                if winb < (float(row1[1]) /  float(row2[4])):
                    winb = float(row1[1]) / float(row2[4])
                    winbteam = row1[0]
                if winw >  float(row1[1]) / float(row2[4]):
                    winw = float(row1[1]) / float(row2[4])
                    winwteam = row1[0]

#League best PDF value(((PF-PA)/(W+L))/ sos
                if pdfb < ((float(row1[7]) - float(row1[8]))/(float(row1[1])+ float(row1[2])))/float(row2[4]):
                    pdfb = ((float(row1[7]) - float(row1[8]))/(float(row1[1])+ float(row1[2])))/float(row2[4])
                if pdfw > ((float(row1[7]) - float(row1[8]))/(float(row1[1])+ float(row1[2])))/float(row2[4]):
                    pdfw = ((float(row1[7]) - float(row1[8]))/(float(row1[1])+ float(row1[2])))/float(row2[4])                
    return winb, winw, winbteam, winwteam, pdfb, pdfw



win_scale = win_scaled('nfl_standings.csv', 'nfl_sos.csv')
#print(win_scaled('nfl_standings.csv', 'nfl_sos.csv'))




# Wins / strength of sos


hvic = float(hdat[1])/hsos
hvic = (hvic-win_scale[1])/(win_scale[0] - win_scale[1])
avic = float(adat[1])/asos
avic = (avic-win_scale[1])/(win_scale[0] - win_scale[1])

#print("win/sos" , hvic, avic)




#Pythagorean win value (PF)/(PA + PF)

hpyth = int(hdat[7])/(int(hdat[7]) + int(hdat[8]))

apyth = int(adat[7])/(int(adat[7]) + int(adat[8]))

#print("pyth", hpyth, apyth)




#Point Differential Value  (((PF-PA)/(W+L))/ sos

hpdv = float((int(hdat[7]) - int(hdat[8]))/(int(hdat[1])+int(hdat[2]))) / hsos
hpdv = (hpdv - win_scale[5])/(win_scale[4] - win_scale[5])
apdv = float((int(adat[7]) - int(adat[8]))/(int(adat[1])+int(adat[2]))) / asos
apdv = (apdv - win_scale[5])/(win_scale[4] - win_scale[5])

#print("PDF value", hpdv, apdv)

#Win percentage W/(W+L)

hwin = int(hdat[1])/(int(hdat[1]) + int(hdat[2]))

awin = int(adat[1])/(int(adat[1]) + int(adat[2]))


#print("win %", hwin, awin)




#Points scored value
#Scaling (out of 100) League PF
pfd = int(pfb)- int(pfw)

#Home and away PF grade out of 100
hpfgrade = (int(hdat[7])-int(pfw))/(pfd)
apfgrade = (int(adat[7])-int(pfw))/(pfd)

#print("pfgrade", hpfgrade, apfgrade)

#Points against value
#Scaling (out of 100) League PA
pad = int(paw)- int(pab)

#Home and away PF grade out of 100
hpagrade = 1 - (int(hdat[8]) - int(pab))/int(paw)
apagrade = 1 - (int(adat[8]) - int(pab))/int(paw)

#print("pagrade", hpagrade, apagrade)







#Put all these values together to grade team
# vic*.25 + pyth*.25 + PDF*.25 + W%*.1 + PF*.05 + PA*.05

hgrade = .25*hvic + .25*hpyth + .25*hpdv + hwin*.1 + hpfgrade*.05 + hpagrade* 0.05
agrade = .25*avic + .25*apyth + .25*apdv + awin*.1 + apfgrade*.05 + apagrade* 0.05

#print('GRADE: ', hgrade, agrade)





# Last 3 game results
file_path = "results.csv"
file = open(file_path, "r")
reader = csv.reader(file)
lines = list(reader)
hresult = []
aresult = []
k = 0
# Reverse the list of lines
reversed_lines = reversed(lines)

# Process the file from the bottom
for row in reversed_lines:

    # Check if the team played as either home or away
    if home in row[1]:
        hresult.extend([row[2], row[5], row[4].replace(" ", ""), 'a'])
        
    if home in row[4]:
        hresult.extend([row[2], row[5], row[1].replace(" ", ""), 'h'])
    
    if away in row[1]:
        aresult.extend([row[2], row[5], row[4].replace(" ", ""), 'a'])
        
    if away in row[4]:
        aresult.extend([row[2], row[5], row[1].replace(" ", ""), 'h'])
    
    # Break the loop if we have the last three results
    if len(hresult) == 12 and len(aresult) == 12:
        break

  
file.close()


#print(hresult, aresult)


#Breaks down the last 3 games, based on margain, as well as opponent power ranking and home or away

file = open("pffranks.csv", "r")
reader = csv.reader(file)

hgame = []
agame=[]
for row in reader:
    if hresult[3] == 'a' and hresult[2] in row[1]:
        hgame.extend([int(hresult[0]) - int(hresult[1]), row[0], 'a'])

    if hresult[3] == 'h' and hresult[2] in row[1]:
        hgame.extend([int(hresult[1]) - int(hresult[0]), row[0], 'h'])

    if hresult[7] == 'a' and hresult[6] in row[1]:
        hgame.extend([int(hresult[4]) - int(hresult[5]), row[0], 'a'])

    if hresult[7] == 'h' and hresult[6] in row[1]:
        hgame.extend([int(hresult[5]) - int(hresult[4]), row[0], 'h'])

    if hresult[11] == 'a' and hresult[10] in row[1]:
        hgame.extend([int(hresult[8]) - int(hresult[9]), row[0], 'a'])

    if hresult[11] == 'h' and hresult[10] in row[1]:
        hgame.extend([int(hresult[9]) - int(hresult[8]), row[0], 'h'])

    if aresult[3] == 'a' and aresult[2] in row[1]:
        agame.extend([int(aresult[0]) - int(aresult[1]), row[0], 'a'])

    if aresult[3] == 'h' and aresult[2] in row[1]:
        agame.extend([int(aresult[1]) - int(aresult[0]), row[0], 'h'])

    if aresult[7] == 'a' and aresult[6] in row[1]:
        agame.extend([int(aresult[4]) - int(aresult[5]), row[0], 'a'])

    if aresult[7] == 'h' and aresult[6] in row[1]:
        agame.extend([int(aresult[5]) - int(aresult[4]), row[0], 'h'])

    if aresult[11] == 'a' and aresult[10] in row[1]:
        agame.extend([int(aresult[8]) - int(aresult[9]), row[0], 'a'])

    if aresult[11] == 'h' and aresult[10] in row[1]:
        agame.extend([int(aresult[9]) - int(aresult[8]), row[0], 'h'])


file.close()


hmom= []
#GOOD TEAM
if float(hgame[1]) < 16.5:
#WIN
    if int(hgame[0]) > 0:
        hmom.extend([int(hgame[0])*(33-int(hgame[1]))])
#LOSS
    if int(hgame[0]) < 0:
        hmom.extend([int(hgame[0])*(int(hgame[1]))])
        
#BAD TEAM
if float(hgame[1]) > 16.5:
#WIN
    if int(hgame[0]) > 0:
        hmom.extend([int(hgame[0])*(33-int(hgame[1]))])
#LOSS
    if int(hgame[0]) < 0:
        hmom.extend([int(hgame[0])*(int(hgame[1]))])

#GOOD TEAM
if float(hgame[4]) < 16.5:
#WIN
    if int(hgame[3]) > 0:
        hmom.extend([int(hgame[0])*(33-int(hgame[4]))])
#LOSS
    if int(hgame[3]) < 0:
        hmom.extend([int(hgame[0])*(int(hgame[4]))])
        
#BAD TEAM
if float(hgame[4]) > 16.5:
#WIN
    if int(hgame[3]) > 0:
        hmom.extend([int(hgame[0])*(33-int(hgame[4]))])
#LOSS
    if int(hgame[3]) < 0:
        hmom.extend([int(hgame[0])*(int(hgame[4]))])

#GOOD TEAM
if float(hgame[7]) < 16.5:
#WIN
    if int(hgame[6]) > 0:
        hmom.extend([int(hgame[0])*(33-int(hgame[7]))])
#LOSS
    if int(hgame[6]) < 0:
        hmom.extend([int(hgame[0])*(int(hgame[7]))])
        
#BAD TEAM
if float(hgame[7]) > 16.5:
#WIN
    if int(hgame[6]) > 0:
        hmom.extend([int(hgame[0])*(33-int(hgame[7]))])
#LOSS
    if int(hgame[6]) < 0:
        hmom.extend([int(hgame[0])*(int(hgame[7]))])

home_mom = hmom[0] + hmom[1] + hmom[2]
#rint(home_mom)


amom= []
#GOOD TEAM
if float(agame[1]) < 16.5:
#WIN
    if int(agame[0]) > 0:
        amom.extend([int(agame[0])*(33-int(agame[1]))])
#LOSS
    if int(agame[0]) < 0:
        amom.extend([int(agame[0])*(int(agame[1]))])
        
#BAD TEAM
if float(agame[1]) > 16.5:
#WIN
    if int(agame[0]) > 0:
        amom.extend([int(agame[0])*(33-int(agame[1]))])
#LOSS
    if int(agame[0]) < 0:
        amom.extend([int(agame[0])*(int(agame[1]))])

#GOOD TEAM
if float(agame[4]) < 16.5:
#WIN
    if int(agame[3]) > 0:
        amom.extend([int(agame[0])*(33-int(agame[4]))])
#LOSS
    if int(agame[3]) < 0:
        amom.extend([int(agame[0])*(int(agame[4]))])
        
#BAD TEAM
if float(agame[4]) > 16.5:
#WIN
    if int(agame[3]) > 0:
        amom.extend([int(agame[0])*(33-int(agame[4]))])
#LOSS
    if int(agame[3]) < 0:
        amom.extend([int(agame[0])*(int(agame[4]))])

#GOOD TEAM
if float(agame[7]) < 16.5:
#WIN
    if int(agame[6]) > 0:
        amom.extend([int(agame[0])*(33-int(agame[7]))])
#LOSS
    if int(agame[6]) < 0:
        amom.extend([int(agame[0])*(int(agame[7]))])
        
#BAD TEAM
if float(agame[7]) > 16.5:
#WIN
    if int(agame[6]) > 0:
        amom.extend([int(agame[0])*(33-int(agame[7]))])
#LOSS
    if int(agame[6]) < 0:
        amom.extend([int(agame[0])*(int(agame[7]))])

away_mom = amom[0] + amom[1] + amom[2]
#print(away_mom)


file.close()


#Divisional matchup?

if hdiv == adiv:
    div = 'yes'
else:
        div = 'no'
    
#print("DIV? ", div)


#Use values to rank teams and predict matchups

spread = float((agrade - hgrade - .05) * 30)

tot_mom = (-home_mom + away_mom)/(32*14)

tot_spread = spread + tot_mom


#Adjusting the spread to make sure it is a half or full point
if int(tot_spread) > 0 and (int(tot_spread) - float(tot_spread)) < -.249:
    tot_spread = float(int(tot_spread) + .5)

if int(tot_spread) < 0 and (int(tot_spread) - float(tot_spread)) > .249:
    tot_spread = float(int(tot_spread) - .5)
else:
    tot_spread = int(tot_spread)
    
#Converting home team grade to star grade (out of 5)
hgradel = ''

if hgrade > .6:
    hgradel = '*****'

elif hgrade > .45:
    hgradel = '****'
    
elif hgrade > .35:
    hgradel = '***'
    
elif hgrade > .25:
    hgradel = '**'
    
else:
    hgradel = '*'


#Converting away team grade to star grade (out of 5)
agradel = ''

if agrade > .6:
    agradel = '*****'

elif agrade > .5:
    agradel = '****'
    
elif agrade > .4:
    agradel = '***'
    
elif agrade > .25:
    agradel = '**'
    
else:
    agradel = '*'


#Predicted Point total of matchup

#Points for
pftot = (int(hdat[7]) + int(adat[7]))/(int(hdat[1]) + int(hdat[2]) + int(adat[1]) + int(adat[2]))
patot = (int(hdat[8]) + int(adat[8]))/(int(hdat[1]) + int(hdat[2]) + int(adat[1]) + int(adat[2]))

pttot = int(int(pftot + patot)/(int(asos) + int(hsos))*32)


print(home, " Team Grade: ", hgradel)
print(away, " Team Grade: ", agradel)
print("Predicted Spread: ", tot_spread)
print("Predicted Point Total: ", pttot)


