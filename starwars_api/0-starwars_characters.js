#!/usr/bin/node
// Prints all characters of a Star Wars movie, in the order of the
// "characters" list returned by the /films/ endpoint.
const request = require('request');

const movieId = process.argv[2];
const url = `https://swapi-api.hbtn.io/api/films/${movieId}`;

// Fetch one URL and resolve with its parsed JSON body
function getJSON (url) {
  return new Promise((resolve, reject) => {
    request(url, (error, response, body) => {
      if (error) {
        reject(error);
      } else {
        resolve(JSON.parse(body));
      }
    });
  });
}

async function printCharacters () {
  try {
    const film = await getJSON(url);
    // Fetch each character one at a time so names print in order
    for (const characterUrl of film.characters) {
      const character = await getJSON(characterUrl);
      console.log(character.name);
    }
  } catch (error) {
    console.error(error);
  }
}

printCharacters();
