import { test, expect } from '@playwright/test';

const MESSAGE = 'CipherScope AI - Modern Cryptography Test 2026';

async function openModernCrypto(page) {
  await page.goto('/');
  await page.getByRole('button', {
    name: 'Modern Cryptography',
    exact: true
  }).click();
}

for (const algorithm of ['aes', 'chacha20', 'des']) {
  test(`${algorithm.toUpperCase()} - key generation, encryption and decryption`, async ({ page }) => {
    await openModernCrypto(page);

    await page.locator('#modern-algorithm').selectOption(algorithm);

    await page.getByRole('button', { name: 'Generate Key' }).click();

    await expect(page.locator('#modern-key')).not.toHaveValue('', {
      timeout: 30000
    });

    await page.locator('#modern-message').fill(MESSAGE);

    await page.getByRole('button', { name: 'Encrypt Message' }).click();

    const encryptedResult = page.locator('.modern-result-content pre');
    await expect(encryptedResult).toBeVisible({ timeout: 30000 });

    const encryptedData = await encryptedResult.textContent();
    expect(encryptedData).toBeTruthy();

    await page.getByRole('button', { name: 'Decrypt', exact: true }).click();

    await page.locator('#modern-message').fill(encryptedData);

    await page.getByRole('button', { name: 'Decrypt Message' }).click();

    await expect(encryptedResult).toContainText(MESSAGE, {
      timeout: 30000
    });
  });
}

test('RSA - generate keys, encrypt and decrypt', async ({ page }) => {
  await openModernCrypto(page);

  await page.getByRole('button', { name: /^RSA/ }).click();

  await page.getByRole('button', {
    name: 'Generate RSA Key Pair'
  }).click();

  await expect(page.getByPlaceholder(
    'Generate or paste your public key...'
  )).not.toHaveValue('', { timeout: 30000 });

  await page.getByPlaceholder(
    'Enter the message you want to encrypt...'
  ).fill(MESSAGE);

  await page.getByRole('button', { name: 'Encrypt Message' }).click();

  const result = page.locator('.rsa-result pre');
  await expect(result).toBeVisible({ timeout: 30000 });

  const ciphertext = await result.textContent();

  await page.getByRole('button', { name: 'Decrypt', exact: true }).click();

  await page.getByPlaceholder(
    'Paste the encrypted ciphertext...'
  ).fill(ciphertext);

  await page.getByRole('button', { name: 'Decrypt Message' }).click();

  await expect(result).toContainText(MESSAGE, { timeout: 30000 });
});

test('ElGamal - generate keys, encrypt and decrypt', async ({ page }) => {
  await openModernCrypto(page);

  await page.getByRole('button', { name: /^ElGamal/ }).click();

  await page.getByRole('button', {
    name: 'Generate ElGamal Keys'
  }).click();

  await expect(page.getByPlaceholder(
    'Generated public key...'
  )).not.toHaveValue('', { timeout: 30000 });

  const message = 'HELLO';

  await page.getByPlaceholder('Enter a message...').fill(message);

  await page.getByRole('button', { name: 'Encrypt Message' }).click();

  const error = page.locator('.elgamal-error');
  await expect(error).toBeHidden({ timeout: 10000 });

  const result = page.locator('.elgamal-result pre');
  await expect(result).toBeVisible({ timeout: 15000 });

  const ciphertext = await result.textContent();
  expect(() => JSON.parse(ciphertext)).not.toThrow();

  await page.getByRole('button', { name: 'Decrypt', exact: true }).click();

  await page.getByPlaceholder('Paste encrypted JSON...').fill(ciphertext);

  await page.getByRole('button', { name: 'Decrypt Message' }).click();

  await expect(result).toContainText(message, { timeout: 15000 });
});
test('ECDH - both parties derive the same shared secret', async ({ page }) => {
  await openModernCrypto(page);

  await page.getByRole('button', { name: /^ECDH/ }).click();

  const publicKey = page.getByPlaceholder(
    'Your public key will appear here...'
  );

  const privateKey = page.getByPlaceholder(
    'Your private key will appear here...'
  );

  const peerKey = page.getByPlaceholder(
    'Paste the public key received from the other party...'
  );

  const generateButton = page.getByRole('button', {
    name: 'Generate My Key Pair'
  });

  await generateButton.click();

  await expect(publicKey).not.toHaveValue('', { timeout: 30000 });

  const publicA = await publicKey.inputValue();
  const privateA = await privateKey.inputValue();

  await generateButton.click();

  await expect(publicKey).not.toHaveValue(publicA, { timeout: 30000 });

  const publicB = await publicKey.inputValue();
  const privateB = await privateKey.inputValue();

  // Party A derives using Party B's public key.
  await privateKey.fill(privateA);
  await peerKey.fill(publicB);

  await page.getByRole('button', {
    name: 'Derive Shared Secret'
  }).click();

  const sharedResult = page.locator('.ecdh-result pre');
  await expect(sharedResult).toBeVisible({ timeout: 30000 });

  const sharedA = await sharedResult.textContent();

  // Party B derives using Party A's public key.
  await privateKey.fill(privateB);
  await peerKey.fill(publicA);

  await page.getByRole('button', {
    name: 'Derive Shared Secret'
  }).click();

  await expect(sharedResult).toBeVisible({ timeout: 30000 });

  const sharedB = await sharedResult.textContent();

  expect(sharedA.trim()).toBe(sharedB.trim());
});

for (const algorithm of ['ed25519', 'rsa', 'ecdsa']) {
  test(`${algorithm.toUpperCase()} - sign, verify and reject modified message`, async ({ page }) => {
    await page.goto('/');

    await page.getByRole('button', {
      name: 'Hashing & Signatures',
      exact: true
    }).click();

    await page.locator('.signature-field select').selectOption(algorithm);

    await page.getByRole('button', {
      name: 'Generate Key Pair'
    }).click();

    const keyFields = page.locator('.signature-field textarea');

    await expect(keyFields.nth(0)).not.toHaveValue('', {
      timeout: 30000
    });

    await page.getByPlaceholder(
      'Enter the original message...'
    ).fill(MESSAGE);

    await page.getByRole('button', {
      name: 'Sign Message'
    }).click();

    await expect(keyFields.nth(3)).not.toHaveValue('', {
      timeout: 30000
    });

    const signature = await keyFields.nth(3).inputValue();

    await page.getByPlaceholder(
      'Enter the signed message...'
    ).fill(MESSAGE);

    await page.getByPlaceholder(
      'Paste the signature...'
    ).fill(signature);

    await page.getByRole('button', {
      name: 'Verify Signature'
    }).click();

    const verification = page.locator('.signature-result');

    await expect(verification).toContainText(
      'Signature verified successfully',
      { timeout: 30000 }
    );

    // A modified message must not pass verification.
    await page.getByPlaceholder(
      'Enter the signed message...'
    ).fill(MESSAGE + ' MODIFIED');

    await page.getByRole('button', {
      name: 'Verify Signature'
    }).click();

    await expect(verification).toContainText(
      'Signature verification failed',
      { timeout: 30000 }
    );
  });
}

