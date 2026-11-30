import { test, expect } from '@playwright/test';

const MESSAGE = 'ATTACK AT DAWN';

async function openClassicalCrypto(page) {
  await page.goto('/');
  await page.getByRole('button', {
    name: 'Classical Cryptography',
    exact: true
  }).click();
}

async function selectAlgorithm(page, algorithm) {
  await page.locator('#crypto-algorithm').selectOption(algorithm);
}

async function encrypt(page, message = MESSAGE) {
  await page.locator('#crypto-text').fill(message);

  await page.getByRole('button', {
    name: 'Encrypt',
    exact: true
  }).click();

  await page.getByRole('button', {
    name: 'Encrypt Message',
    exact: true
  }).click();

  const result = page.locator('.crypto-result pre');
  await expect(result).toBeVisible({ timeout: 15000 });

  return (await result.textContent()).trim();
}

async function decrypt(page, ciphertext) {
  await page.getByRole('button', {
    name: 'Decrypt',
    exact: true
  }).click();

  await page.locator('#crypto-text').fill(ciphertext);

  await page.getByRole('button', {
    name: 'Decrypt Message',
    exact: true
  }).click();

  const result = page.locator('.crypto-result pre');
  await expect(result).toBeVisible({ timeout: 15000 });

  return (await result.textContent()).trim();
}

test('Caesar - encrypt and decrypt', async ({ page }) => {
  await openClassicalCrypto(page);
  await selectAlgorithm(page, 'caesar');

  const encrypted = await encrypt(page);
  const decrypted = await decrypt(page, encrypted);

  expect(decrypted).toBe(MESSAGE);
});

test('Additive - encrypt and decrypt', async ({ page }) => {
  await openClassicalCrypto(page);
  await selectAlgorithm(page, 'additive');

  const encrypted = await encrypt(page);
  const decrypted = await decrypt(page, encrypted);

  expect(decrypted).toBe(MESSAGE);
});

test('Multiplicative - encrypt and decrypt', async ({ page }) => {
  await openClassicalCrypto(page);
  await selectAlgorithm(page, 'multiplicative');

  await page.locator('#multiplicative-key').fill('5');

  const encrypted = await encrypt(page);
  const decrypted = await decrypt(page, encrypted);

  expect(decrypted).toBe(MESSAGE);
});

test('Vigenere - encrypt and decrypt', async ({ page }) => {
  await openClassicalCrypto(page);
  await selectAlgorithm(page, 'vigenere');

  await page.locator('#crypto-key').fill('LEMON');

  const encrypted = await encrypt(page);
  const decrypted = await decrypt(page, encrypted);

  expect(decrypted).toBe(MESSAGE);
});

test('Playfair - encrypt and decrypt', async ({ page }) => {
  await openClassicalCrypto(page);
  await selectAlgorithm(page, 'playfair');

  await page.locator('#crypto-key').fill('MONARCHY');

  const encrypted = await encrypt(page, 'INSTRUMENTS');
  const decrypted = await decrypt(page, encrypted);

  expect(decrypted.replace(/X+$/g, '')).toBe('INSTRUMENTS');
});

test('Affine - encrypt and decrypt', async ({ page }) => {
  await openClassicalCrypto(page);
  await selectAlgorithm(page, 'affine');

  await page.locator('#affine-a').fill('7');
  await page.locator('#affine-b').fill('3');

  const encrypted = await encrypt(page);
  const decrypted = await decrypt(page, encrypted);

  expect(decrypted).toBe(MESSAGE);
});

test('Hill - encrypt and decrypt', async ({ page }) => {
  await openClassicalCrypto(page);
  await selectAlgorithm(page, 'hill');

  await page.locator('#hill-key').fill('3,3,2,5');

  const encrypted = await encrypt(page, 'HELP');
  const decrypted = await decrypt(page, encrypted);

  expect(decrypted.startsWith('HELP')).toBeTruthy();
});

test('Rail Fence - encrypt and decrypt', async ({ page }) => {
  await openClassicalCrypto(page);
  await selectAlgorithm(page, 'rail-fence');

  await page.locator('#rail-count').fill('3');

  const encrypted = await encrypt(page);
  const decrypted = await decrypt(page, encrypted);

  expect(decrypted).toBe(MESSAGE);
});

test('Caesar Brute Force - analyze encrypted text', async ({ page }) => {
  await openClassicalCrypto(page);
  await selectAlgorithm(page, 'brute-force');

  await page.locator('#crypto-text').fill('KHOOR ZRUOG');

  await page.getByRole('button', {
    name: 'Run Brute Force'
  }).click();

  const result = page.locator('.crypto-result pre');
  await expect(result).toBeVisible({ timeout: 15000 });
  await expect(result).toContainText('HELLO WORLD');
});

test('Frequency Analysis - analyze letter frequencies', async ({ page }) => {
  await openClassicalCrypto(page);
  await selectAlgorithm(page, 'frequency-analysis');

  await page.locator('#crypto-text').fill('EEEEAAAABBCD');

  await page.getByRole('button', {
    name: 'Analyze Frequencies'
  }).click();

  const result = page.locator('.crypto-result pre');
  await expect(result).toBeVisible({ timeout: 15000 });
  await expect(result).toContainText('E: 4 occurrences');
  await expect(result).toContainText('A: 4 occurrences');
});
