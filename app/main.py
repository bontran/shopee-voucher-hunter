import asyncio

from playwright.async_api import async_playwright


async def main():
    print("Shopee Voucher Hunter")
    print("----------------------")

    async with async_playwright() as playwright:

        print("Starting Chromium...")

        browser = await playwright.chromium.launch(
            headless=False
        )

        page = await browser.new_page()

        print("Opening test page...")

        response = await page.goto(
            "https://example.com",
            wait_until="domcontentloaded",
        )

        title = await page.title()

        print(f"HTTP status: {response.status if response else 'unknown'}")
        print(f"Page title: {title}")

        await browser.close()

        print("Browser closed.")
        print("Environment ready ✅")


if __name__ == "__main__":
    asyncio.run(main())