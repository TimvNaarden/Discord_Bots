import discord 

def help_embed():  
    help_embed = discord.Embed(title="Hoe doe je een bestelling", description=
"""
**Stap 1:** Om een bestelling te starten, type `!bestelling @user` 
Voorbeeld: `!bestelling @Drupert` 
**Stap 2:** U ontvangt een privé bericht, van de afhaalchinees bot.
**Stap 3:** Stuur het item dat je wil bestellen, doe dit 1 voor 1.
voorbeeld: 
eerste bericht `1 kaneelbroodje` 
tweede bericht `2 frikandelbroodjes`
de gekozen items worden toegevoegd aan jou lijst.
Gebruik eventueel `!verwijder` om je bestelling te verwijderen. 
**Stap 3:** type `stop` om je bestelling te beëindigen.
"""
, color=discord.Color.red())
    return help_embed

def info_embed():
    info_embed = discord.Embed(title="Informatie afhaalchinees bot", description=
"""
**Algemeen:**
`!info`: Informatie over gebruik van Afhaalchinees discord bot
`!help`: Bij hulp voor het plaatsen van een bestelling.
`!rol`: Geeft de Albertheijn rol zodat je een melding krijgt wanneer iemand naar Albertheijn gaat.

**Bestelling plaatsen (bij iemand anders):**
`!bestelling @user`: Geef een bestelling op aan iemand die naar Albertheijn gaat.
`!lijst`: Geeft jouw bestelling weer

**Bestellingen openen (ander kunnen bij jou bestellen):**
`!appie`: Voor wanneer je naar de Albertheijn gaat, zodat andere gebruikers een bestelling bij jou kunnen plaatsen. 
`!mijnbestellingen`: Geef een menu met daarin alle bestellingen die bij jou zijn gedaan.
`!stopbestellingen`: Zorgt ervoor dat niemand meer een bestelling bij jou kan doen.
`!klaar`: Voor wanneer gebruikers hun bestelling kunnen ophalen.

""", color=discord.Color.red())
    return info_embed