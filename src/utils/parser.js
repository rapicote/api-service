// parser.js
import { readFileSync, writeFileSync } from 'fs';
import { join } from 'path';
import { stringify } from 'json-stringify-safe';

const filePath = join(__dirname, 'data.json');

const data = readFileSync(filePath, 'utf8');
const parsedData = JSON.parse(data);

class Parser {
  getData() {
    return parsedData;
  }
}

const parser = new Parser();

export default parser;