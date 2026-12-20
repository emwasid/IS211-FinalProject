-- Final Project tables

drop table if exists my_team;
drop table if exists players;

create table players (
    id integer primary key autoincrement,
    name varchar(255) not null,
    position varchar(255) not null,
    team varchar(255) not null,
    games integer not null,
    points float not null,
    points_per_game float not null
);

create table my_team (
    id integer primary key autoincrement,
    player_name varchar not null
);






