def agent_b(state):
    print("Agent B running")

    state["playwright_code"] = {
        "FR-FA-01": """
import { test, expect } from '@playwright/test';

test('Valid Login', async ({ page }) => {
    await page.goto('https://the-internet.herokuapp.com/login');

    await page.fill('#username', 'tomsmith');
    await page.fill('#password', 'SuperSecretPassword!');
    await page.click('button[type="submit"]');

    await expect(page).toHaveURL(/secure/);
});
"""
    }

    return state
