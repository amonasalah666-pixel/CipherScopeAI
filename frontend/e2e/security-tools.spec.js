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

    await page.locator('#url-input').fill('not a url');
    await page.getByRole('button', { name: 'Analyze URL' }).click();
    await expect(page.locator('.url-error')).toContainText('spaces', {
      timeout: 5000
    });
    await expect(page.locator('.url-result-content')).not.toBeVisible();
  });

  test('URL benchmark table remains scrollable on mobile', async ({ page }) => {
    await page.setViewportSize({ width: 375, height: 812 });
    await page.route('**/api/security/url/models', (route) =>
      route.fulfill({
        status: 200,
        contentType: 'application/json',
        body: JSON.stringify({
          success: true,
          best_model: 'Random Forest',
          split_strategy: 'Grouped train/validation/test',
          features_count: 15,
          comparison: [{
            model: 'Random Forest',
            accuracy: 0.98,
            precision: 0.98,
            recall: 0.98,
            f1_score: 0.98,
            validation_f1_score: 0.97,
            roc_auc: 0.99,
            selected: true
          }]
        })
      })
    );
    await page.goto('/');
    await page.getByRole('button', {
      name: /Malicious URL Detection/
    }).last().click();

    const tableWrap = page.locator('.url-benchmark-table-wrap');
    await expect(tableWrap).toBeVisible();
    await expect(page.locator('.url-table-scroll-hint')).toBeVisible();
    const dimensions = await tableWrap.evaluate((element) => ({
      clientWidth: element.clientWidth,
      scrollWidth: element.scrollWidth
    }));
    expect(dimensions.scrollWidth).toBeGreaterThan(dimensions.clientWidth);
    expect(await page.evaluate(() =>
      document.documentElement.scrollWidth <= document.documentElement.clientWidth
    )).toBe(true);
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

  test('Phishing benchmark table remains horizontally scrollable on mobile', async ({ page }) => {
    await page.setViewportSize({ width: 375, height: 812 });
    await page.route('**/api/security/phishing/models', (route) =>
      route.fulfill({
        status: 200,
        contentType: 'application/json',
        body: JSON.stringify({
          success: true,
          comparison: [{
            Model: 'Linear SVM',
            Accuracy: 0.99,
            Precision: 0.99,
            Recall: 0.99,
            'F1 Score': 0.99,
            'Validation F1 Score': 0.98,
            Selected: true,
            'True Negative': 98,
            'False Positive': 1,
            'False Negative': 1,
            'True Positive': 97
          }]
        })
      })
    );

    await page.goto('/');
    await page.getByRole('button', {
      name: /AI Phishing Detector/
    }).last().click();
    await page.getByRole('button', { name: 'Run Benchmark' }).click();

    const tableWrap = page.locator('.phishing-benchmark-table-wrap');
    await expect(tableWrap).toBeVisible();
    await expect(page.locator('.phishing-table-scroll-hint')).toBeVisible();
    await expect(page.getByRole('heading', { name: 'Confusion Matrices' })).toBeVisible();
    await expect(page.getByRole('table', { name: 'Linear SVM confusion matrix' })).toContainText('98');
    await expect(page.getByRole('table', { name: 'Linear SVM confusion matrix' })).toContainText('97');

    const dimensions = await tableWrap.evaluate((element) => ({
      clientWidth: element.clientWidth,
      scrollWidth: element.scrollWidth
    }));
    expect(dimensions.scrollWidth).toBeGreaterThan(dimensions.clientWidth);

    const documentFitsViewport = await page.evaluate(() =>
      document.documentElement.scrollWidth <= document.documentElement.clientWidth
    );
    expect(documentFitsViewport).toBe(true);
  });

  test('AI Performance benchmark tables remain scrollable on mobile', async ({ page }) => {
    await page.setViewportSize({ width: 375, height: 812 });
    await page.route('**/api/security/phishing/models', (route) =>
      route.fulfill({
        status: 200,
        contentType: 'application/json',
        body: JSON.stringify({
          success: true,
          comparison: [{
            Model: 'Linear SVM',
            Accuracy: 0.98,
            Precision: 0.98,
            Recall: 0.98,
            'F1 Score': 0.98,
            'Validation F1 Score': 0.97,
            Selected: true
          }]
        })
      })
    );
    await page.route('**/api/security/url/models', (route) =>
      route.fulfill({
        status: 200,
        contentType: 'application/json',
        body: JSON.stringify({
          success: true,
          best_model: 'Random Forest',
          split_strategy: 'Grouped train/validation/test',
          features_count: 15,
          comparison: [{
            model: 'Random Forest',
            accuracy: 0.98,
            precision: 0.98,
            recall: 0.98,
            f1_score: 0.98,
            validation_f1_score: 0.97,
            roc_auc: 0.99,
            selected: true
          }]
        })
      })
    );
    await page.goto('/');
    await page.locator('.navigation .nav-item').nth(5).click();
    await page.getByRole('button', { name: 'Run Benchmark' }).click();

    const tableWraps = page.locator('.aipl-table-wrap');
    await expect(tableWraps).toHaveCount(2);
    for (const tableWrap of await tableWraps.all()) {
      await expect(tableWrap.locator('.aipl-table-scroll-hint')).toBeVisible();
      const dimensions = await tableWrap.evaluate((element) => ({
        clientWidth: element.clientWidth,
        scrollWidth: element.scrollWidth
      }));
      expect(dimensions.scrollWidth).toBeGreaterThan(dimensions.clientWidth);
    }
    expect(await page.evaluate(() =>
      document.documentElement.scrollWidth <= document.documentElement.clientWidth
    )).toBe(true);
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
