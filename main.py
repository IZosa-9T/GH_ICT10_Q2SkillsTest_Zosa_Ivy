# Working with Dictionaries

from pyscript import display, document, window


# Club 1---The MeowFia

club1 = {
    'Name' : 'The Meowfia',
    'Description' : 'A club where you can express your thoughts through art.',
    'Meeting time' : 'Thursdays, 3-5pm',
    'Location' : 'Room 10',
    'Club Moderator' : 'Longhair',
    'Members' : '6'
}

def Meowfia(e):
    document.getElementById('clubname').innerHTML = " "
    document.getElementById('clubdescription').innerHTML = " "
    document.getElementById('clubmeeting').innerHTML = " "
    document.getElementById('clublocation').innerHTML = " "
    document.getElementById('clubmoderator').innerHTML = " "
    document.getElementById('clubmember').innerHTML = " "

    display(f'Club : {club1['Name']}', target='clubname')
    display(f'Description : {club1['Description']}', target='clubdescription')
    display(f'Meeting Time : {club1['Meeting time']}', target='clubmeeting')
    display(f'Location : {club1['Location']}', target='clublocation')
    display(f'Moderator : {club1['Club Moderator']}', target='clubmoderator')
    display(f'Number of Members : {club1['Members']}', target='clubmember')


# Club 2---The Nine Lives Circle

club2 = {
    'Name' : 'The Nine Lives Circle',
    'Description' : 'Polish your sports skills here!',
    'Meeting time' : 'Wednesdays, 2-4pm',
    'Location' : 'Room 83',
    'Club Moderator' : 'Bobtail',
    'Members' : '8'
}

def TheNineLivesCircle(e):
    document.getElementById('clubname').innerHTML = " "
    document.getElementById('clubdescription').innerHTML = " "
    document.getElementById('clubmeeting').innerHTML = " "
    document.getElementById('clublocation').innerHTML = " "
    document.getElementById('clubmoderator').innerHTML = " "
    document.getElementById('clubmember').innerHTML = " "

    display(f'Club : {club2['Name']}', target='clubname')
    display(f'Description : {club2['Description']}', target='clubdescription')
    display(f'Meeting Time : {club2['Meeting time']}', target='clubmeeting')
    display(f'Location : {club2['Location']}', target='clublocation')
    display(f'Moderator : {club2['Club Moderator']}', target='clubmoderator')
    display(f'Number of Members : {club2['Members']}', target='clubmember')


# Club 2---Whisker Writers Guild

club3 = {
    'Name' : 'Whisker Writers Guild',
    'Description' : 'You will be everything but stumped here.',
    'Meeting time' : 'Mondays, 3-5pm',
    'Location' : 'Room 53',
    'Club Moderator' : 'Maine Coon',
    'Members' : '5'
}

def WhiskerWritersGuild(e):
    document.getElementById('clubname').innerHTML = " "
    document.getElementById('clubdescription').innerHTML = " "
    document.getElementById('clubmeeting').innerHTML = " "
    document.getElementById('clublocation').innerHTML = " "
    document.getElementById('clubmoderator').innerHTML = " "
    document.getElementById('clubmember').innerHTML = " "

    display(f'Club : {club3['Name']}', target='clubname')
    display(f'Description : {club3['Description']}', target='clubdescription')
    display(f'Meeting Time : {club3['Meeting time']}', target='clubmeeting')
    display(f'Location : {club3['Location']}', target='clublocation')
    display(f'Moderator : {club3['Club Moderator']}', target='clubmoderator')
    display(f'Number of Members : {club3['Members']}', target='clubmember')


