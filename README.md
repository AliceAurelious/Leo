# Leo Discord Bot 

This is a small discord textbot I wrote when I was bored in school.
It's inspired by a Chatbot of the Company I am currently employed at.

## Usage

To use the bot you have the following options

```
$THING ++
```
This will write a nice message about someone/something if they did something helpful for example

```
$THING --
```
This will write a mean message about someone/something if they were annoying to you for example

```
!addnice
```
This will add a nice Slogan to Leo's database.
You need to include an XXX in your message for the bot to be able to be nice aboute someone/somthing.
Optionally if you want to include the Sender of the ++ to it Include YYY in it.

```
!addnice
```
This will add a mean Slogan to Leo's database
You need to include an XXX in your message for the bot to be able to be mean aboute someone/somthing.
Optionally if you want to include the Sender of the -- to it Include YYY in it.

## Instalation

To install the dependencies of the bot run
```
pip install -r ./requirements.txt
```
You also need to create a .env file where you add the discord token to.
You will also need to to a bunch of stuff in the Discord Developer-Portal and Create an Application There
The bot also needs a place where it can run and do its thing.

## DB Manager

the dbmanager.py is a programm to help manage all the lines added to the bot database
