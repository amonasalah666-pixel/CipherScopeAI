import { test, expect } from '@playwright/test';

test('CipherScope AI - application loads correctly', async ({ page }) => {
  const consoleErrors = [];

  page.on('pageerror', error => {
    consoleErrors.push(error.message);
  });

  await page.goto('/');

  await expect(page).toHaveTitle(/CipherScope/i);
  await expect(page.locator('body')).toContainText(/CipherScope AI/i);

  expect(consoleErrors).toEqual([]);
});
