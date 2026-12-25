const fs = require('node:fs');

const input = 'reports/results.json';
if (!fs.existsSync(input)) {
  console.error('No Jest results found to convert.');
  process.exit(1);
}

const escapeXml = (value) => String(value)
  .replace(/&/g, '&amp;')
  .replace(/</g, '&lt;')
  .replace(/>/g, '&gt;')
  .replace(/"/g, '&quot;')
  .replace(/'/g, '&apos;')
  .replace(/[\x00-\x08\x0B\x0C\x0E-\x1F]/g, '');

const results = JSON.parse(fs.readFileSync(input, 'utf8'));
const suites = results.testResults.map((suite) => {
  const cases = suite.assertionResults.map((test) => {
    const attributes = `name="${escapeXml(test.title)}" classname="${escapeXml(test.ancestorTitles.join('.'))}"`;
    if (test.status === 'failed') {
      return `<testcase ${attributes}><failure>${escapeXml(test.failureMessages.join('\n'))}</failure></testcase>`;
    }
    if (test.status !== 'passed') return `<testcase ${attributes}><skipped/></testcase>`;
    return `<testcase ${attributes}/>`;
  }).join('');
  return `<testsuite name="${escapeXml(suite.name)}" tests="${suite.assertionResults.length}">${cases}</testsuite>`;
}).join('');

fs.writeFileSync('reports/junit.xml', `<?xml version="1.0" encoding="UTF-8"?><testsuites>${suites}</testsuites>\n`);
