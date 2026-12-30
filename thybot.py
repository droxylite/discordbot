import discord
from discord.ext import commands

const { Client, GatewayIntentBits } = require('discord.js');

bot = commands.Bot(command_prefix="!")

client.on('messageCreate', async (message) => {
  if (message.content === '!no') {
    await message.reply('no');
  }
});

bot.login('mtufuckutndnowtkdtfdtfr');
