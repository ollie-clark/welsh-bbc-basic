# welsh-bbc-basic

## Description

A Python script to patch a standard BBC BASIC 2 ROM image to replace the keywords with Welsh translations.

## Usage

Download the Python script, edit the file locations at the top to point at your BASIC ROM image and where you want the Welsh version, cross your fingers and run the script.

## Development

Why did I do this? It's a good question.

Someone suggested it as a joke. Then I thought "can I just search and replace" (you can't) and then I wondered why you can't. Which turned into 6 hours of disassembling the BASIC ROM and attempting to make the character count of the Welsh keywords exactly equal to the original character count.

All the BASIC keywords are fully translated (table in the source code). I discovered there's a good reason Acorn never translated BASIC at all. It's really hard. You have 764 bytes exactly to store the keyword table (not a byte more or less) and the ordering matters for keyword lookup for short keywords so you can't just do a search and replace.

I think this might be the first translated BBC BASIC in existence. There's a rumour of another Welsh one but I can't find it anywhere. All the foreign version of the BBC came with English BASIC.

Also, I can't actually speak Welsh so apologies for the translations. I did my best. Feel free to improve them!
