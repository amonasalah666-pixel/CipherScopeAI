import { test, expect } from '@playwright/test';

test('All main navigation sections open correctly', async ({ page }) => {
  await page.goto('/');

  const sections = [
    { name: 'Dashboard', heading: 'Security Dashboard' },
    { name: 'Classical Cryptography', heading: 'Classical Cryptography' },
    { name: 'Cryptanalysis Lab', heading: 'Cryptanalysis Lab' },
    { name: 'Modern Cryptography', heading: 'Modern Cryptography' },
    { name: 'AI Phishing Detector', heading: 'AI Phishing Detector' },
    { name: 'AI Performance Lab', heading: 'AI Performance Lab' },
    { name: 'Malicious URL Detection', heading: 'Malicious URL Detection' },
    { name: 'Password Security', heading: 'Password Security' },
    { name: 'Hashing & Signatures', heading: 'Hashing & Signatures' },
    { name: 'Settings', heading: 'Settings' },
  ];

  for (const section of sections) {
    await page.getByRole('button', { name: section.name, exact: true }).click();

    await expect(
      page.getByRole('heading', { name: section.heading, exact: true }).first()
    ).toBeVisible();

    if (section.name === 'AI Performance Lab') {
      await expect(
        page.getByRole('button', { name: 'Run Benchmark', exact: true })
      ).toBeVisible();
    }
  }
});


