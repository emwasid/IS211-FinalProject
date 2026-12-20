import sqlite3
from flask import Flask, render_template, request, redirect, session
app = Flask(__name__)

app.secret_key = 'is211 final project secret key'

POSITIONS = ['QB', 'RB', 'WR', 'TE']

def get_db():
    connection = sqlite3.connect('fantasy.db')
    connection.row_factory = sqlite3.Row
    return connection

def get_my_names():
    connection = get_db()
    rows = connection.execute('select player_name from my_team').fetchall()
    connection.close()

    my_names = []
    for row in rows:
        my_names.append(row['player_name'])
    return my_names

@app.route('/')
def home():
    return redirect('/top10')

@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        #print(request.form)
        if request.form['username'] == 'league_manager@email.com' and request.form['password'] == 'password':
            session['logged_in'] = True
            return redirect('/top10')
        else:
            error = 'Wrong username or password, please try again'
    return render_template('login.html', error=error)



@app.route('/logout')
def logout():
    session['logged_in'] = False
    return redirect('/top10')

@app.route('/top10')
def top10():
    if not session.get('logged_in'):
        return redirect('/login')

    connection = get_db()
    players = connection.execute('select * from players order by points desc limit 10 ').fetchall()
    connection.close()
    #print(f'{len(players)} players found for the Top 10')

    title = 'Top 10 Overall'
    my_names = get_my_names()
    return render_template('top10.html', title=title, players=players, positions=POSITIONS, my_names=my_names)

@app.route('/top10/<position>')
def top10_position(position):
    if not session.get('logged_in'):
        return redirect('/login')

    position = position.upper()
    if position not in POSITIONS:
        return redirect('/top10')

    connection = get_db()
    players = connection.execute('select * from players where position = ? order by points desc limit 10', [position]).fetchall()
    connection.close()
    #print(f'Showing the top 10 {position}s')

    title = f'Top 10 {position}s'
    my_names = get_my_names()
    return render_template('top10.html', title=title, players=players, positions=POSITIONS, my_names=my_names)


@app.route('/myteam',methods=['GET', 'POST'])
def my_team():
    if not session.get('logged_in'):
        return redirect('/login')

    connection = get_db()
    error = None

    if request.method == 'POST':
        player_name = request.form['player_name']
        #print(f'Adding {player_name} to my team')

        already_added = connection.execute('select * from my_team where player_name = ?', [player_name]).fetchone()
        if already_added:
            error = f'{player_name} is already on your team'
        else:
            connection.execute('insert into my_team(player_name) values (?)', [player_name])
            connection.commit()
            connection.close()

            return redirect('/myteam')

    team = connection.execute(' select my_team.id, players.name, players.position, players.team, players.points, players.points_per_game from my_team join players on my_team.player_name = players.name order by players.points desc').fetchall()

    players = connection.execute('select name, position, team from players order by name').fetchall()
    connection.close()

    total = 0
    for player in team:
        total = total + player['points']
    total = round(total, 1)

    return render_template('my_team.html', team=team, players=players, total=total, error=error)

@app.route('/myteam/delete/<int:team_id>', methods=['POST'])
def remove_player(team_id):
    if not session.get('logged_in'):
        return redirect('/login')

    connection = get_db()
    connection.execute('delete from my_team where id = ?', [team_id])
    connection.commit()
    connection.close()
    return redirect('/myteam')






if __name__ == '__main__':
    app.run(debug=True)
