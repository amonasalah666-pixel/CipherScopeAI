import { test, expect } from '@playwright/test';

test('Caesar Cipher - encrypt and decrypt correctly', async ({ page }) => {
  await page.goto('/');

  await page.getByRole('button', {
    name: 'Classical Cryptography',
    exact: true
  }).click();

  await page.locator('#crypto-algorithm').selectOption('caesar');

  // Encryption
  await page.locator('#crypto-text').fill('HELLO');
  await page.locator('#crypto-shift').fill('3');

  await page.getByRole('button', { name: 'Encrypt Message' }).click();

  await expect(page.locator('.crypto-result pre')).toContainText('KHOOR');

  // Decryption
  await page.getByRole('button', { name: 'Decrypt', exact: true }).click();

  await page.locator('#crypto-text').fill('KHOOR');

  await page.getByRole('button', { name: 'Decrypt Message' }).click();

  await expect(page.locator('.crypto-result pre')).toContainText('HELLO');
});
