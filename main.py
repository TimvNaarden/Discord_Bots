# Imports and shit
import discord
import embeds
from discord import Intents
from discord.ext import commands

# Default discord bot things

TOKEN = 'TOKEN'
invitelink = 'https://discord.com/api/oauth2/authorize?client_id=1155513462181597255&permissions=8&scope=bot'

intents = Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

# Custom help message
bot.remove_command('help')
@bot.command()
async def help(ctx):
    await ctx.message.author.send(embed=embeds.help_embed())

# Info command
@bot.command()
async def info(ctx):
    await ctx.message.author.send(embed=embeds.info_embed())

# The structure for the order
class orderClass:
    name = ""
    author = ""
    orders = []
    def __init__(self, name, author, orders):
        self.name = name
        self.author = author
        self.orders = orders

#The list, that is going to contain all the orders looks like the following
#[
# ["Name of the one going to ah", "UserInfo for msg", [
#                                                       order -> type of orderClass,
#                                                       ^ repeated for everyone who placed an order
#                                                     ], True or False, if he is accepting orders]
# ^ repeated for everyone who is going to ah
#]
bestellingen = []

# Returns None if target(input) is not going to AH
def getIndexAh(name):
    for order in bestellingen:
        if(order[0] == name):
            return bestellingen.index(order)

# Returns None if target(input) has not placed an order yet  
def getIndexReq(name, index):
    for order in bestellingen[index][2]:
        if(type(order) != orderClass):
            continue
        if(order.name == name):
            return bestellingen[index][2].index(order)
        
# !stopbestelingen command
@bot.command()
async def stopbestellingen(ctx):
    if (getIndexAh(ctx.author.name) == None):
        await ctx.channel.send("Je gaat nog niet naar de Albert Heijn, gebruik `!appie` om aan te geven dat je naar de ah gaat!")
        return
    bestellingen[getIndexAh(ctx.author.name)][3] = False
    
    # Mention alle mensen met de Albert Heijn rol, dat gebruiker naar de appie gaat
    rol = discord.utils.get(ctx.guild.roles, name="Albert Heijn")
    
    if rol:
        message = f'{rol.mention}, {ctx.author.mention} neemt geen bestellingen meer aan!'
        await ctx.channel.send(message)
    else:
        # Message voor als de rol niet bestaat
        await ctx.channel.send(f"{ctx.author.mention} neemt geen bestellingen meer aan!")
    return

    

# !appie command
@bot.command()
async def appie(ctx):
    # Gaat de gebruiker nog niet naar de appie?
    if (getIndexAh(ctx.author.name) == None):
        # Voeg de gebruiker toe aan de lijst
        bestellingen.append([ctx.author.name, ctx.author, [], True])
        
        # Mention alle mensen met de Albert Heijn rol, dat gebruiker naar de appie gaat
        rol = discord.utils.get(ctx.guild.roles, name="Albert Heijn")
        
        if rol:
            message = f'{rol.mention}, {ctx.author.mention} gaat naar de Appie, geef snel een bestelling op!'
            await ctx.channel.send(message)
        else:
            # Message voor als de rol niet bestaat
            await ctx.channel.send(f"{ctx.author.mention} gaat naar de Appie, geef snel een bestelling op!")
        return
    # Waarschuw de gebruiker dat hij al naar de appie gaat
    await ctx.channel.send("Je gaat al naar de Albert Heijn, gebruik `!klaar` om aan te geven als je klaar bent!")

# !mijnbestellingen command
@bot.command()
async def mijnbestellingen(ctx):
    # String die naar de gebruiker wordt verzonden
    bestelling_text = ""

    # gaat de gebruiker überhaupt wel naar de appie?
    if (getIndexAh(ctx.author.name) == None):
        await ctx.channel.send("Je gaat niet naar de Albert Heijn, gebruik eerst `!appie`")
    
    # Voor elke persoon die een order heeft geplaats
    for order in bestellingen[getIndexAh(ctx.author.name)][2]:
        print(order)
        # Naam van de persoon die een order heeft geplaatst
        bestelling_text += "**" + order.name + ":**\n"
        # Voor elke order die de gebruiker geplaatst heeft
        for string in order.orders:
            bestelling_text += string + "\n"
        bestelling_text += "\n"
    # Stuur het bericht
    await ctx.channel.send(f"**Je bestellingen:**\n{bestelling_text}")

# !lijst command
@bot.command()
async def lijst(ctx):
    # String die naar de gebruiker wordt verzonden
    bestelling_text = ""

    #Voor iedereen die naar de appie gaat
    for c in bestellingen:
        # Voor elke order die geplaatst is
        for r in c[2]:
            # Heeft de gebruiker dit order geplaats?
            if(r.author != ctx.author):
                continue
            # Naam van de persoon bij wie jij een order hebt geplaatst
            bestelling_text += "**" + c[0] + ":**\n"
            for string in r.orders:
                bestelling_text += string + "\n"
            bestelling_text += "\n"
    
    # Stuur het bericht
    await ctx.channel.send(f"**Je bestelling:**\n{bestelling_text}")

# !rol command
@bot.command()
async def rol(ctx):
    # Rol eigenschappen
    rol_naam = 'Albert Heijn'
    rol_color = discord.Colour(0x00C0FF)
    rol = discord.utils.get(ctx.guild.roles, name=rol_naam)

    # Maak rol aan als die niet bestaat
    if rol is None:
        try:
            rol = await ctx.guild.create_role(name=rol_naam, color=rol_color)
        except discord.Forbidden:
            await ctx.send("Sorry, ik heb geen toestemming om de rol aan te maken.")
            return
    # Geef de gebruiker de rol
    try:
        await ctx.author.add_roles(rol)
        await ctx.send(f"Je hebt nu de rol '{rol.name}'.")
    except discord.Forbidden:
        await ctx.send("Sorry, ik heb geen toestemming om de rol aan jou te geven.")
    except discord.HTTPException:
        await ctx.send("Er is een fout opgetreden bij het uitvoeren van deze actie.")
            
# !bestelling @target command
@bot.command()
async def bestelling(ctx, gebruiker: discord.Member):
    ahName = gebruiker.name
    reqName = ctx.author.name
    ahIndex = getIndexAh(ahName)
    
    # Check if target is going to Albert Heijn
    if (ahIndex == None):
        await ctx.send("Het lijkt erop dat deze gebruiker niet naar de Albert Heijn gaat")
        return
    
    if(bestellingen[ahIndex][3] == False):
       await ctx.channel.send(f'{gebruiker.mention} neemt geen bestelligen meer aan')
       return
    
    await ctx.message.author.send(f'Geef je bestelling voor {gebruiker.mention}, bij vragen over hoe je dit doet; gebruik `!help`')

    # Check if user has already an order for specific person
    if(getIndexReq(reqName, ahIndex) == None):
        bestellingen[ahIndex][2] = [orderClass(reqName, ctx.author, [])]

    reqIndex = getIndexReq(reqName, ahIndex)
    while True:
        try:
            user_response = await bot.wait_for('message', check=lambda message: message.author == ctx.author and message.guild is None)
            if user_response.content.lower() == 'stop':
                await ctx.message.author.send("Bedankt voor je bestelling!")
                break
            if user_response.content.lower() == '!verwijder':
                bestellingen[ahIndex][2][reqIndex].orders = []  # Verwijder alle items voor de gebruiker
                await ctx.message.author.send("Je hele bestelling is verwijderd.")
            elif user_response.content.lower() != '!lijst' and user_response.content.lower() != '!help':
                bestellingen[ahIndex][2][reqIndex].orders.append(user_response.content)
        except Exception as e:
            print(e)

        bestelling_text = '\n'.join(bestellingen[ahIndex][2][reqIndex].orders)
        await ctx.message.author.send(f"**Je bestelling:**\n{bestelling_text}")

# !klaar command
@bot.command()
async def klaar(ctx):
    ahName = ctx.author.name
    ahIndex = getIndexAh(ahName)
    
    # Check if target is going to Albert Heijn
    if (ahIndex == None):
        await ctx.send("Jij gaat niet naar de Albert Heijn")
        return
    # Waarschuw alle mensen met een bestelling
    for p in bestellingen[ahIndex][2]:
        await p.author.send(f'Je bestelling bij {p.author.mention} is klaar')  

    # Bestelling is klaar, verwijderen maar
    del bestellingen[ahIndex]    

@bot.event
async def on_message(message):
    if message.content.startswith('!') and not bot.get_command(message.content[1:]):
        await message.channel.send(f"Command `{message.content}` is niet gevonden.")
    
    await bot.process_commands(message)

# Default discord bot things
@bot.event
async def on_ready():
    print("Online as", bot.user.name)

bot.run(TOKEN)