import { test, expect } from '@playwright/test';

test.describe('CipherScope AI - Security Tools', () => {

  test('URL Detection - analyze a website URL', async ({ page }) => {
    await page.goto('/');

    await page.getByRole('button', {
      name: 'Malicious URL Detection',
      exact: true
    }).click();

    await page.locator('#url-input').fill('https://www.google.com');

    await page.getByRole('button', {
      name: 'Analyze URL'
    }).click();

    await expect(page.locator('.url-result-content')).toBeVisible({
      timeout: 30000
    });

    await expect(page.locator('.url-verdict strong').first()).not.toBeEmpty();
  });

  test('Phishing Detector - analyze a suspicious message', async ({ page }) => {
    await page.goto('/');

    await page.getByRole('button', {
      name: 'AI Phishing Detector',
      exact: true
    }).click();

    await page.getByPlaceholder(
      'Paste an email, SMS, or suspicious message here...'
    ).fill(
      'URGENT: Your bank account is suspended. Click here immediately to verify your password and avoid losing access.'
    );

    await page.getByRole('button', {
      name: 'Analyze Message'
    }).click();

    await expect(page.locator('.phishing-output')).toBeVisible({
      timeout: 30000
    });

    await expect(
      page.locator('.phishing-verdict strong')
    ).not.toBeEmpty();
  });

  test('Password Security - generate hash and verify password', async ({ page }) => {
    await page.goto('/');

    await page.getByRole('button', {
      name: 'Password Security',
      exact: true
    }).click();

    await page.getByPlaceholder('Enter a password...')
      .fill('CipherScope_Test_2026!');

    await page.getByRole('button', {
      name: 'Generate Password Hash'
    }).click();

    await expect(page.locator('.password-result code')).toBeVisible({
      timeout: 30000
    });

    await page.getByPlaceholder('Enter password for verification...')
      .fill('CipherScope_Test_2026!');

    await page.getByRole('button', {
      name: 'Verify Password'
    }).click();

    await expect(
      page.locator('.password-verification')
    ).toContainText('Password Matched', { timeout: 30000 });
  });

  test('SHA-256 - generate a valid 64-character digest', async ({ page }) => {
    await page.goto('/');

    await page.getByRole('button', {
      name: 'Hashing & Signatures',
      exact: true
    }).click();

    await page.getByPlaceholder(
      'Enter the text you want to hash...'
    ).fill('CipherScope AI');

    await page.getByRole('button', {
      name: 'Generate SHA-256'
    }).click();

    const digest = page.locator('.hashing-result code');

    await expect(digest).toBeVisible({ timeout: 30000 });

    await expect(digest).toHaveText(/^[a-f0-9]{64}$/i);
  });

});
