# Payments

## Accelerated checkouts and accelerated checkout buttons

### Accelerated checkout buttons

### Amazon Pay with Shopify Payments

### Activating Apple Pay

Apple Pay provides an accelerated checkout process that lets customers pay quickly and securely through your online store. When you activate Apple Pay, it displays as a payment method in the Payments section of your Shopify Checkout.

When a customer pays for their order using Apple Pay, they don't need to manually enter their credit card information or shipping address. The customer taps or clicks the Apple Pay button, scans their fingerprint or uses Face ID on their compatible device, and then their device sends the payment information to the payment provider.

You don't pay any extra fees for accepting payments with Apple Pay. You continue to pay the normal processing fees associated with your payment provider. Learn more about accelerated checkouts.

### Requirements

To activate Apple Pay for your online store, you must meet the following requirements:

- You need to use a credit card payment provider that supports Apple Pay. You can use Shopify Payments with Apple Pay. Alternatively, search for Apple Pay in the list of third-party payment providers in Settings > Payments.
- You must have SSL activated on your online store's domain.
- Your store must follow Apple's Acceptable Use Guidelines.

##### Note

If you use Stripe as your payment pr


# Activate Apple Pay

If you meet the requirements and your payment provider offers Apple Pay, then you can activate Apple Pay for your online store in your Shopify admin.

## Steps:

- From your Shopify admin, go to Settings > Payments.
- In the section for your credit card payment provider, click Manage.
- In the Wallets section, select Apple Pay.
- Click Save.

From your Shopify admin, go to Settings > Payments.

In the section for your credit card payment provider, click Manage.

In the Wallets section, select Apple Pay.

Click Save.

- From the Shopify app, tap > Settings.
- In the Store settings section, tap Payments.
- In the section for your credit card payment provider, tap Manage.
- In the Wallets section, select Apple Pay.
- Tap Save.

From the Shopify app, tap > Settings.

In the Store settings section, tap Payments.

In the section for your credit card payment provider, tap Manage.

In the Wallets section, select Apple Pay.

Tap Save.

## Devices that support Apple Pay

To pay using Apple Pay on your online store, your customers must use Safari on one of the devices that are compatible with Apple Pay.

## Requirements for subscriptions

To let your customers use Apple Pay when purchasing subscription products through your online store, you need to meet additional requirements beyond the standard Apple Pay requirements:

- You must use Shopify Payments.
- Customers must pay with a Mastercard or Visa card.

Some subscription apps might not support accelerated checkouts, such as Apple Pay, for subscription products. If you use a subscription app, then review the app's documentation or contact the app developer to confirm compatibility with Apple Pay.

If your store is password protected, then your customers can't pay for digital subscription products. Learn more about password protection on your store.

If you are using a payment provider, then you don't need to add a Stripe verification file to your website. Shopify automatically manages the domain verification process for you.


## Activate Apple Pay

In the Store settings section, tap Payments.
In the section for your credit card payment provider, tap Manage.
In the Wallets section, select Apple Pay.
Tap ✓.

### Activate Apple Pay when using Shopify Payments in France

If your business is based in France and you use Shopify Payments, then you can activate Apple Pay for your online store in your Shopify admin.

#### Steps:

- From your Shopify admin, go to Settings > Payments.
- In the Shopify Payments section, click Manage.
- In the Advanced settings section, click Manage.
- In the Wallets section, click Activate for Apple Pay.

- From the Shopify app, tap > Settings.
- In the Store settings section, tap Payments.
- In the Shopify Payments section, tap Manage.
- In the Advanced settings section, tap Manage.
- In the Wallets section, tap Activate for Apple Pay.

### Customer experience

When a customer visits your online store using a compatible device, an accelerated checkout button with the Apple Pay logo is displayed.


# Apple Pay Troubleshooting

The customer can tap or click the button to make a purchase with Apple Pay. The shipping and billing information that they added to their Apple Pay wallet displays, as well as the cost of the order, shipping rates, and taxes. The customer then has to authenticate the purchase. The authentication process is different depending on which type of compatible device the customer is using.

When Apple Pay is active, it also displays as a payment method in the Payments section of the Shopify Checkout.

## Apple Pay isn't displayed in your Shopify admin

If you use Cybersource, Authorize.net, or First Data Payeezy, and you don't have the option to activate Apple Pay in your Shopify admin, then you need to ask your payment processor to turn on network tokenization. If you use Stripe, then ensure that you have accepted the Terms of Service specific to Apple Pay from your Stripe dashboard. If you're not sure who your payment processor is, then you should contact your bank, or to your merchant account provider.

## Apple Pay button isn't displayed at checkout

If the Apple Pay button doesn't display in your checkout, then make sure that you meet all the requirements for using Apple Pay.

If your customer is using the Buy Button to pay for their order, then Apple Pay isn't offered because it's not supported by the Buy Button sales channel.

Apple Pay isn't displayed in the checkout when the Company name field is Required as part of the checkout process.

## Apple Pay button isn't displayed in the cart drawer

If you have a cart drawer or a cart pop-up on your online store, then the Apple Pay button might not display. You can add Javascript to your theme to make sure that the button displays in your cart drawer.

## Apple Pay button is displayed but isn't responsive

If you use a supported App


## Your customer can't enter a discount code

Your customers can use discount codes with Apple Pay only if they enter a discount code on the checkout page before clicking the Apple Pay button. If you include the Apple Pay button on the cart page, then your customers can't go to the checkout page to enter a discount code. To make sure your customers can use discount codes with Apple Pay, you need to display the Apple Pay button on the checkout page.

## Your customer receives an error when checking out with Apple Pay on a Mac

If your customer receives an error message when trying to check out with Apple Pay on a Mac, then there might be a communication problem between their phone and their computer. To verify connectivity, the customer must make sure the phone and the computer meet the following setup requirements:

- The phone and computer are close to each other
- Bluetooth is turned on
- The phone and computer are both logged in to the same iCloud account

## You receive a currency error on abandoned checkouts when using Apple Pay

If you notice an error message similar to "Credit card Apple Pay currency not equal to transaction currency" in the payment events of an abandoned checkout, then complete the following steps:

- Confirm that your international markets and currencies are set up correctly. Learn more about pricing in local currencies and testing your multiple currency setup.
- Reach out to your customer and have them confirm the following details about their Apple Pay account: That their Apple Pay account supports cross-border transactions. That there's no missing information (such as country details) on their Apple Pay profile. That there's no restrictions on their credit card imposed by their bank. The bank might also be prohibiting transactions on the


# Apple Pay

Your customer might also need to try another payment method or use a different card to complete the checkout.

## Shipping limitations

Due to partial postal code availability from Apple Pay, carrier-calculated shipping rates in certain remote regions of Canada might be calculated incorrectly. Most Canadian addresses aren't affected by this issue.

## Other ways to accept Apple Pay

In addition to accepting Apple Pay through your online store checkout, you can also accept Apple Pay payments in person and through mobile apps.

### Apple Pay in person

Apple Pay is available in person when you use Shopify POS and a supported card reader such as the WisePad 3 card reader, the Tap & Chip reader, or the Chipper 2X BT card reader. This feature also works with Tap to Pay on iPhone. Your customers can pay with Apple Pay by tapping their iPhone or Apple Watch on any supported card reader. The payment is processed immediately, and the customer doesn't have to produce their credit card, or enter their payment details using the keyboard of their iOS device.

#### Note

If a customer makes an in-person order over a certain amount, then they might not be able to use Apple Pay to pay for the order. These limits are usually set by the customer's bank or the card brands. Apple has more information about limits when using Apple Pay in person. Limits for Apple Pay are generally higher than for tap payments using the actual credit card itself, so encourage your customers to use Apple Pay when they have it, to make higher-value tap payments more likely to be approved.

### Apple Pay Cash

Apple Pay Cash is available if your business is located in the United States and you use Shopify POS with a supported card reader. You can offer your customers the option of paying with their Apple Pay Cash card using an iPhone or an Apple Watch. If you're located outside of the United States, then consult with your payment p


# Enabling Google Pay

Google Pay lets customers pay easily and securely through your online store using an accelerated checkout process. When a customer pays for their order by using Google Pay, they don't need to manually enter their credit card information or shipping address. The customer taps the Google Pay button and Google Pay provides that information to the payment provider. Learn more about accelerated checkouts.

## Apple Pay in mobile apps

Apple Pay is available if your store has an iOS app using the iOS Buy SDK.

### What credit cards can my customers use with Apple Pay?

The credit card payment provider you use determines which credit cards your customers can use when they buy your products using Apple Pay. To use Apple Pay, your customers have to add their credit card information to their Apple Pay wallet. If the payment provider you use doesn't accept the type of credit card a customer adds to their Apple Pay wallet, then that customer isn't able to buy your products using Apple Pay.

### How is an Apple Pay order displayed?

To use Apple Pay, your payment processor must support network tokenization. As a result, the last four digits of the customer's credit card number in an order's payment details aren't displayed. Instead the last four digits of the customer's Apple Pay device account number are displayed.

### Can I accept only Apple Pay at checkout?

To offer Apple Pay at checkout, you must have at least one credit card type active on your Shopify Payments account.

##### Note

Shopify POS supports Apple Pay Cash when using the Tap & Chip reader or the Chipper 2X BT card reader, or when using Tap to Pay on iPhone or Tap to Pay on Android.

### FAQ

The following are frequently asked questions about Apple Pay functionality, credit card compatibility, and order display.

##### Note

Provider to check whether they support Discover.





## Google Pay requirements

You don't pay any extra fees for accepting Google Pay. You continue to pay the normal processing fees associated with your payment provider.

To activate the Google Pay button for your online store, you need to meet the following requirements:

- You need to use a credit card payment provider that lists Google Pay as an available payment method. You can use Shopify Payments with Google Pay in all regions except France, or you can search for Google Pay as a payment method in the list of third-party payment providers in Settings > Payments.
- Your store must adhere to the Google Pay API Terms of Service and Acceptable Use Policy.

## Activate Google Pay

To activate Google Pay from your Shopify admin:

- Go to Settings > Payments.
- In the section for your credit card payment provider, click Manage.
- Select Google Pay in the Wallets section.
- Click Save.

To activate Google Pay from the Shopify app:

- Tap > Settings.
- In the Store settings section, tap Payments.
- In the section for your credit card payment provider, tap Manage.
- Select Google Pay in the Wallets section.
- Tap Save or Tap ✓.

## Google Pay customer experience

When a customer visits your online store, a button with the Google Pay logo displays. If your customer has the Google Pay app installed, then they can tap…


```markdown
## Troubleshooting

### Google Pay not showing in the Shopify admin

You can use Shopify Payments with Google Pay in all regions except France, or you can search for Google Pay as a payment method in the list of third-party payment providers in Settings > Payments.

#### Tip

You can use the Payment methods menu on the Third-party payment providers page in your admin to filter available third-party payment providers by which payment methods are supported, including Google Pay.

#### Discounts not applied to purchases

If Google Pay isn't applying discounts, then check that a valid address was selected in the Google Pay window. For products that don't require a shipping address, such as digital products, Google won't apply the discount.

### Exploring PayPal payment integrations and fees

Source: https://help.shopify.com/en/manual/payments/paypal/supported-providers

## Exploring PayPal payment integrations and fees

Because of PayPal's global availability, it's one of the most commonly used payment providers on the Shopify platform. Shopify supports the following PayPal payment integrations:

- PayPal Express Checkout
- PayPal Payflow Pro
- PayPal Wallet (only available in France and the United States)
- Venmo

#### Caution

PayPal Standard isn't an available payment method integration.

### PayPal Express Checkout

It's recommended that you use PayPal Express over PayPal Standard, as PayPal Standard is discontinued and will eventually lose support on Shopify. PayPal Express offers enhanced reliability by eliminating the need for PayPal to send Instant Payment Notifications (IPNs) to Shopify. This reduces the risk of lost notifications that could delay order processing on the Shopify side.

#### Key features of PayPal Express Checkout

Consider the following features of PayPal E
```

# PayPal Express Checkout:

- Detailed order summary: PayPal Express Checkout provides a detailed order summary with descriptions for all line items.
- Automated order cancellations: When an order is canceled on Shopify, the refund process is automated, eliminating the need for manual refunds through your PayPal account.
- Accelerated onboarding: You can start accepting payments immediately without requiring a PayPal account. Registration can be completed later after receiving payments from customers.
- One-click checkout button: PayPal Express Checkout includes a one-click accelerated checkout button, allowing customers to log in to their PayPal accounts and make payments without entering any address details.

## Venmo integration

To use PayPal's Venmo integration, you must be based in the United States, and using an upgraded Shopify Checkout. Select merchants can also accept Venmo using PayPal Wallet with Shopify Payments.

For more information about purchases on Venmo, visit Purchasing with Venmo Online FAQ.

Venmo is an online money-transfer service that allows customers in the United States to make payments directly from the Venmo app on their mobile devices. If you're a merchant in the United States, and have PayPal Express Checkout activated in your checkout, then Venmo automatically displays as an accelerated payment option on your store to eligible customers.

To pay for their order using Venmo in your checkout, customers must meet the following eligibility criteria:

- Customers must be located in the United States.
- Customers must have the latest version of the Venmo app installed on their mobile device.
- Customers must use their connected browser in the Venmo app, with cookies accepted. Venmo doesn't support private browsing or incognito mode.
- Customers must have activated the online purchases setting within their Venmo app.


# PayPal and Amazon Pay Integration with Shopify Payments

## Fees and exclusions

When using PayPal payment providers, additional fees might apply. For detailed information on fee structures and account options, review PayPal's account options.

## Third-party transaction fees

Third-party transaction fees apply on all third-party and alternate payment gateways, even when Shopify Payments is activated. However, if you have Shopify Payments activated, then PayPal and manual payments are excluded from third-party transaction fees. Learn more about third-party transaction fees.

## Exemptions of third-party transaction fees for Shopify Plus

Stores on the Shopify Plus plan that use Shopify Payments as the primary gateway will have third-party transaction fees waived for all other payment methods used, including all PayPal integrations.

## Using PayPal for Shopify bills

Depending on your store's location, you might have the option to use PayPal to pay your Shopify bills. This payment method isn't available in the United States or India. For more information, refer to Available payment methods for your Shopify bills.

## Activating Amazon Pay with Shopify Payments

Amazon Pay with Shopify Payments is a fast, easy, and trusted way for your customers to make purchases on your online store by using payment and shipping information stored in their Amazon accounts. 

There's no additional fee for using Amazon Pay with Shopify Payments, and you can manage orders made using Amazon Pay through your Shopify admin. Learn more about secure checkouts from Amazon Pay.

### Eligibility for Amazon Pay with Shopify Payments

To use Amazon Pay with Shopify Payments, you need to meet all of the following requirements:

- You're based in the United States
- You sell in USD
- You have Shopify Payments activated
- You're using the most upgraded version of Shopify


## Pricing and fees for Amazon Pay with Shopify Payments

When you activate Amazon Pay with Shopify Payments, your current Amazon Pay pricing agreement no longer applies. Instead, all Amazon Pay transactions are subject to your Shopify Payments pricing agreement, based on your subscription plan, with no additional fees for Amazon Pay transactions.

If you have Shopify Payments activated, then Amazon Pay transactions are excluded from third-party transaction fees. Learn more about third-party transaction fees.

## Activate Amazon Pay with Shopify Payments

Ensure that you meet all the requirements to activate Amazon Pay for Shopify Payments.

### Steps:

- From your Shopify admin, go to Settings > Payments.
- In the Shopify Payments section, click Manage.
- In the Manage section, click Manage Payment Methods.
- In the Wallets section, select Amazon Pay.
- Click Save.

From your Shopify admin, go to Settings > Payments.

In the Shopify Payments section, click Manage.

In the Manage section, click Manage Payment Methods.

In the Wallets section, select Amazon Pay.

Click Save.

After you agree to provide your Shopify store with access to your Amazon Payments merchant account, Amazon Pay displays as an active payment provider in the Shopify Payments section.

You don't need to use your Amazon Pay merchant account in Amazon Seller Central to manage new transactions and reporting. New orders using Amazon Pay with Shopify Payments won't be displayed in your Amazon Pay merchant account within Seller Central. Instead, all new transactions and reporting for Amazon Pay with Shopify Payments are managed in your Shopify admin and are subject to your Shopify Payments pricing agreement, based on your subscription plan.

Learn more about Amazon Pay with Shopify Payments and activating Amazon Pay on Shopify from Amazon Pay Help.

### Amazon Pay third-party integration

As of January 6, 2025, the Amazon Pay third-party integration is no


# Amazon Pay with Shopify

Longer supported on Shopify stores. If your store is in the United States, then you can offer Amazon Pay with Shopify Payments.

Depending on your store's Shopify plan and your region, if you're using the Amazon Pay third-party integration, then transactions processed through Amazon Pay might be subject to third-party transaction fees. Additionally, Buy with Prime isn't compatible with the Amazon Pay third-party integration.

When using the third-party integration, you get paid by Amazon instead of through Shopify Payments.

Learn more about third-party transaction fees and how you get paid. For Amazon support, refer to the Amazon Pay help center.

## Deactivate Amazon Pay with Shopify Payments

- From your Shopify admin, go to Settings > Payments.
- In the Shopify Payments section, click Manage.
- In the Wallets section, deselect Amazon Pay.
- In the Deactivate Amazon Pay dialog, click Deactivate.
- Click Save.

From your Shopify admin, go to Settings > Payments.

In the Shopify Payments section, click Manage.

In the Wallets section, deselect Amazon Pay.

In the Deactivate Amazon Pay dialog, click Deactivate.

Click Save.

## Getting paid for Amazon Pay transactions

When you activate Amazon Pay with Shopify Payments, your payouts for Amazon Pay transactions are paid through Shopify Payments. You'll no longer receive payout or transaction details from Amazon.

After you capture the payment for an order placed using Amazon Pay, you'll receive payment for your order on your next Shopify Payments payout. You can view a specific payout to find details of each transaction included in the payout. Learn more about receiving payments through Shopify Payouts.

To find details on the Amazon Pay processing fees that you're charged, from your Shopify admin, go to Settings > Payments.

## Customer experience

After you activate Amazon Pay, eligible customers can select Amazon Pay during checkout. The payment process is embedded into the checkout page by default so that your customers can complete their orders w


# Handling Claims and Refunds with Amazon Pay

Customers that select Amazon Pay can access the shipping address and payment information stored in their Amazon account to complete their purchase with an accelerated checkout. Their billing and shipping address is shared with Shopify. Learn more about accelerated checkouts.

## Handling Claims

Any claims made on Amazon Pay purchases made against the A-to-z guarantee are handled by Amazon. If you receive a dispute email from Amazon, then you have 7 days to reply directly to the email or to complete the representation form in Amazon Seller Central with any evidence or required information. You can log in to your Amazon Seller Account to access information about the dispute.

## Refunds with Amazon Pay

Amazon Pay has a refund window limit of 90 days from the date of the original transaction. If you attempt to process a refund for an order after 90 days, then the following error message will display: this_payment_is_too_old_to_be_refunded_it_has_passed_its_90_day_refund_window.

If you need to refund a customer after the 90-day window has passed, then you need to process the refund outside of Shopify. For more information, visit the Amazon Pay Help page.

## Additional Payment Methods

To provide your customers with more payment options at checkout, you can activate additional payment methods on your Shopify store.

### Activate Additional Payment Methods

- From your Shopify admin, go to Settings > Payments.
- In the Additional payment methods section, click Add payment methods.
- Search and select by payment methods or by provider.


## Activate Additional Payment Methods

Choose a provider from the search results, and then click Activate.
- Enter your account credentials for the provider you chose.
- Click Activate.

From your Shopify admin, go to Settings > Payments.

In the Additional payment methods section, click Add payment methods.

Search and select by payment methods or by provider.

Choose a provider from the search results, and then click Activate.

Enter your account credentials for the provider you chose.

Click Activate.

- From the Shopify app, tap > Settings.
- In the Store settings section, tap Payments.
- In the Additional payment methods section, tap Add payment methods.
- Search and select by payment methods or by provider.
- Choose a provider from the search results, and then tap Activate.
- Enter your account credentials for the provider you chose.
- Tap Activate.

From the Shopify app, tap > Settings.

In the Store settings section, tap Payments.

In the Additional payment methods section, tap Add payment methods.

Search and select by payment methods or by provider.

Choose a provider from the search results, and then tap Activate.

Enter your account credentials for the provider you chose.

Tap Activate.

- From the Shopify app, tap > Settings.
- In the Store settings section, tap Payments.
- In the Additional payment methods section, tap Add payment methods.
- Search and select by payment methods or by provider.
- Choose a provider from the search results, and then tap Activate.
- Enter your account credentials for the provider you chose.
- Tap Activate.

From the Shopify app, tap > Settings.

In the Store settings section, tap Payments.

In the Additional payment methods section, tap Add payment methods.

Search and select by payment methods or by provider.

Choose a provider from the search results, and then tap Activate.

Enter your account credentials for the provider you chose.

Tap Activate.

After you've activated an additional payment method, your customers will be able to use it at checkout.

## Additional Payment Method Apps

In addition to the built


## Additional Payment Methods

In payment methods, you can also install additional payment providers as apps from the Payments section in your Shopify admin Settings. However, before you can use these apps, you need to configure and activate them.

To keep information synchronized between Shopify and some additional payment providers, activity on orders that are pending payment might be restricted.

### Install an Additional Payment Method App

- From your Shopify admin, go to Settings > Payments.
- In the Additional payment methods section, click Add payment methods.
- Search and select by payment methods or by provider.
- Choose a provider from the search results, and then click Activate.
- Click Install app to install the additional payment method app.

From your Shopify admin, go to Settings > Payments.

In the Additional payment methods section, click Add payment methods.

Search and select by payment methods or by provider.

Choose a provider from the search results, and then click Activate.

Click Install app to install the additional payment method app.

### Configure and Activate Your Additional Payment Method App

You need to configure and then activate your additional payment method app before you can use it. Each additional payment method app has its own requirements for authentication and configuration, but typically, you're asked to log in or create an account with the payment provider. After you activate the additional payment method app, the payment method is visible on checkout.

##### Steps:

- From your Shopify admin, go to Settings > Payments.
- In the Additional payment methods section, click Add payment methods.
- Search and select by payment methods or by provider.
- Choose a provider from the search results, and then click Activate.
- Click Manage.
- You're redirected to the payment provider's app where you can connect your external account.
- After configuration is complete, click Activate.

From your Shopify admin, go to Settings > Payments.

In the Additional payment methods section, click Add payment methods.


# Payments

Search and select by payment methods or by provider.

Choose a provider from the search results, and then click Activate.

Click Manage.

You're redirected to the payment provider's app where you can connect your external account.

After configuration is complete, click Activate.

## Where to find support for payments

You can contact your payment provider for support from the Payments section in your Shopify admin Settings.

- From your Shopify admin, go to Settings > Payments.
- Choose the payment provider you want to contact:

From your Shopify admin, go to Settings > Payments.

Choose the payment provider you want to contact:

- For your credit card payment provider, click Manage.
- For additional payment methods, click the name of the provider.

- Click More actions > Contact provider.
- Enter your message, and then click Send.

## Cryptocurrency

*Source: https://help.shopify.com/en/manual/payments/additional-payment-methods/cryptocurrency*

Cryptocurrencies are a form of digital or virtual currency that can be transferred directly from person to person over the internet. Cryptocurrencies provide the following advantages to merchants:

- Fast transactions.
- Low processing fees.
- No chargebacks.
- Local and international transactions.
- Payment conversion to any fiat currencies, such as USD or CAD.

### Caution

You need to verify that cryptocurrencies are acceptable as a form of payment in your region before accepting them.

Cryptocurrencies are more volatile than traditional currencies. Consult with your accountant about the best way to handle cryptocurrency payments.

### Considerations for accepting cryptocurrencies

Before accepting cryptocurrencies in your online store, review the following considerations:

- You need to verify that cryptocurrencies are acceptable as a form of payment in your region.





# Shopify Cryptocurrency Payments

You might still be charged third-party transaction fees for payments processed through third-party payment gateways. Refer to your store's Shopify plan for the amount of fees charged.

Due to longer settlement times, cryptocurrency transactions can cause overselling in flash sales. Use a direct payment method like Shopify Payments for the best flash sale performance.

There are no automatic refunds for cryptocurrency payments through Shopify. You need to refund payments manually through your payment gateway.

## Searching for Supported Cryptocurrencies

You can search for which cryptocurrencies are supported in the Shopify checkout by navigating to the Add payment method page in the Payments settings page of your Shopify admin. Selecting cryptocurrencies in the search displays a list of the payment providers that support transactions using all of the cryptocurrencies that you selected.

### Early Access

Accepting USDC with Shopify Payments is currently in early access and isn't available to all eligible stores. You're notified in your Shopify admin when accepting USDC with Shopify Payments is available.

### Steps:

- From your Shopify admin, go to Settings > Payments.
- In the Additional payment methods section, click Add payment methods.
- In the Search by payment method tab, use the search bar to search for cryptocurrency as a keyword.
- In the search results, click the cryptocurrencies that you're interested in accepting. A list of payment providers displays that offer all of the cryptocurrency options that you selected.

From your Shopify admin, go to Settings > Payments.

In the Additional payment methods section, click Add payment methods.

In the Search by payment method tab, use the search bar to search for cryptocurrency as a keyword.

In the search results, click the cryptocurrencies that you're interested in accepting. A list of payment providers displays that offer all of the cryptocurrency options.


# Accepting cryptocurrencies in your Shopify checkout

To accept cryptocurrencies, activate one or more of the following additional payment methods from the Payments page in the Settings section of your Shopify admin:

- Solana Pay supports transactions in United States Dollar Coin (USDC) among other currencies, and enhances customer engagement through built-in loyalty features such as non-fungible token (NFT) gating and discounts. With Solana Pay, transactions are settled in less than a second at minimal cost. For help, refer to these setup instructions.
- Crypto.com accepts over 20 cryptocurrencies including Bitcoin, Ethereum, and Dogecoin. For additional help, refer to these setup instructions.
- BitPay accepts 14 cryptocurrencies including Bitcoin, Bitcoin Lightning, Ethereum, and Dogecoin settled in USD. For additional help, refer to these setup instructions.
- DePay accepts tokens that have liquidity on decentralized exchanges for various blockchains, such as Solana, Ethereum, Polygon, and Base. DePay is a peer-to-peer payment gateway that uses smart contracts for on-the-fly conversion. For additional help, refer to these setup instructions.
- OpenNode accepts Bitcoin and Bitcoin Lightning settled in Bitcoin or fiat. For additional help, refer to these setup instructions.
- Strike accepts Bitcoin Lightning settled in USD. For additional help, refer to Strike's setup instructions.
- Lunu accepts Bitcoin, Ethereum, USDT, USDC, BNB, XRP, and TRX settled in USD, EUR, GBP, or over 70 other fiat currencies. Lunu is located in Europe. For additional help, refer to these setup instructions.
- Bit2Me Commerce accepts a variety of cryptocurrencies including Bitcoin, Ethereum, Tether, and more. Bit2Me is located in Spain and allows for instant conversion to fiat. For additional help, refer to these setup instructions.
- IBEX Pay accepts Bitcoin Lightning with offices in the USA, Mexico, El Salvador and Guatemala and settles the next day in fiat. For additional help, r


# Third-party transaction fees on your Shopify bills

Third-party transaction fees cover the cost for Shopify to provide a secure checkout platform and integrate with external payment providers. Transaction fees vary depending on the Shopify plan that you choose, and are charged in the following circumstances:

- When you use a third-party payment provider to accept customer payments.
- When an order includes store credit or gift cards as a payment method, on Shopify stores created on or after May 12, 2025. For example, if your store uses Shopify Payments and a customer pays for an order using both a credit card and $10 CAD of store credit, then you're charged third-party transaction fees only on the $10 CAD of store credit.

Note: For Shopify stores created on or after May 12, 2025, orders that include store credit or gift cards as a payment method are charged third-party transaction fees on the amount paid for using store credit or gift cards. Store credit and gift card transaction fees don't apply to Shopify stores created before May 12, 2025.


# Third-Party Transaction Fees

If you use Shopify Payments, you aren't charged third-party transaction fees for orders that are processed using the following payment methods:

- Shopify Payments
- Shop Pay
- Shop Pay Installments
- Paypal Express Checkout
- Manual payment methods such as cash, cash on delivery (COD), and bank transfers.

Stores on the Shopify Plus plan that use Shopify Payments as their primary gateway have their transaction fees waived for all other payment methods used, including store credit and gift cards.

How your account is billed for third-party transaction fees depends on your store's transaction volume, any recurring app charges, and the payment provider that you use.

Transaction fees don't apply for POS orders or for manual payment methods, which include cash on delivery (COD), bank deposits, checks, test orders, and draft orders marked as paid or pending. Third-party transaction fees aren't returned to you when you issue an order refund.

Transaction fees are in addition to processing fees charged by your third-party payment provider.

**Note:** The Advanced Cash on Delivery app is no longer available from the Shopify App Store. You can use the standard Cash on Delivery option in your payment settings.

## Calculate Your Third-Party Transaction Fees

Shopify uses this formula to calculate third-party transaction fees for a 30-day period:

`[(cost of products - discounts) + tax + shipping charges] x rate`

The rate for third-party transaction charges varies depending on your pricing plan.

## View a Breakdown of Your Third-Party Transaction Fees

- From your Shopify admin, go to Settings > Billing.
- Click the bill that you want to view in the Past bills section.
- If a bill includes transaction fees, then the Transaction fees section displays the total fees for orders within specific date ranges.

From your Shopify admin, go to Settings > Billing.

Click the bill that you want to view in the Past bills section.

If a bill includes transaction fees, then the Transaction fees section displays the total fees.


## Chargebacks and inquiries

*Source: https://help.shopify.com/en/manual/payments/chargebacks*

### Fraud analysis

*Source: https://help.shopify.com/en/manual/fulfillment/managing-orders/protecting-orders/fraud-analysis*

Shopify’s fraud analysis helps you identify orders that could be fraudulent. Review high-risk orders to avoid potential chargebacks. Fulfilling high risk orders can result in a higher number of chargebacks and that can result in disabling payment processing and removal from Shopify Payments.

Credit card companies can reverse funds for stolen cards after orders are fulfilled. Shopify helps you to gather evidence for any disputed charges. However, the decision to reverse funds is made by the bank that issued the credit card, not by Shopify. Shopify does not cover charge reversals from banks.

Fraud analysis is designed to work with online credit card orders, when Shopify can verify the payment. This means that some types of orders, including those that are processed offline, don’t receive recommendations.

If your store is on the Basic plan and you don't have Shopify Payments, then fraud analysis includes the following:

- indicators
- support for third-party fraud apps.

If your store is on the Grow plan or higher, or you have Shopify Payments on any plan, then fraud analysis includes the following:

- indicators
- support for third-party fraud apps
- fraud recommendations.

### Fraud analysis indicators


# Fraud Analysis

Used to investigate an order that you think might be fraudulent. The indicators can include information such as:

- Whether the credit card used for the order passes AVS checks
- Whether the customer provided the correct CVV code
- Details about the IP address used to place the order
- Whether the customer tried to use more than one credit card.

The full analysis for an order lists all the indicators. These indicators are marked with green, red, or grey icons to help you highlight different behaviour types.

Green indicators show information about the order that is usually seen on legitimate orders. Red indicators show information about the order that is usually seen on fraudulent orders. Grey indicators give you additional information about the order that could be useful.

Indicators can give you ideas about how to investigate an order, but they don't show you how likely it is that an order is fraudulent. If you want to know how likely an order is to be fraudulent, then you should look at the order's fraud recommendation.

## Third-party fraud apps

You can download apps that help with fraud prevention from the Shopify App Store. Indicators and recommendations from these apps show up with Shopify's fraud analysis for each order.

## Automating your fraud prevention strategies using Shopify Flow

Reviewing orders for potential fraud can be time consuming. Fraud analysis helps you to make the decision about whether to fulfill an order. You can create fraud prevention workflows using Shopify Flow to automatically check your orders for potential fraud.

## Fraud recommendations

Fraud analysis gives you a fraud recommendation on all online credit card orders.

The fraud recommendation tells you if an order has a low, medium, or high risk of a chargeback due to fraud. If an order has a medium or a high risk, then it's flagged on the Orders page.


## Fraud Analysis

Flagged orders are brought to your attention with a warning symbol next to the order number, and through notification emails if you subscribe to them.

Fraud recommendations are powered by machine learning algorithms trained on historical transactions across all Shopify stores. These recommendations provide the benefit of years of fraud detection experience, and Shopify continuously improves these algorithms to better identify fraudulent orders.

If an order is at high risk of fraud, you can attempt to verify, cancel, or refund the order.

### View the Fraud Analysis for an Order

- From your Shopify admin, go to Orders.
- Click the order number you want to review. Suspicious orders are flagged with an exclamation mark.

On the order page, you'll see a section called Fraud analysis. If your store is on the Basic plan or higher, you'll see a list of indicators and a button to view the full analysis.

If you're using a third-party fraud app, you'll see the app's recommendations below the Fraud analysis section.

- From the Shopify app, tap the icon.
- Tap the order you want to review. Suspicious orders are flagged with an exclamation mark.

On the order page, you'll see a section called Fraud analysis. If your store is on the Basic plan or higher, you'll see a list of indicators and a button to view the full analysis.

- From the Shopify app, tap the icon.
- Tap the order you want to review. Suspicious orders are flagged with an exclamation mark.

On the order page, you'll see a section called Fraud analysis. If you're on the Basic plan or higher, you'll see a list of indicators and a button to view the full analysis.

### Fraud Analysis Pending

Fraud analysis typically happens immediately, but in rare cases the proc





# Testing fraud analysis

It can take a few minutes for fraud analysis to complete. If you see a message in an order stating that fraud analysis isn't available yet, then you can try refreshing the page or check back in a few minutes. It's a good idea to wait for the fraud analysis to finish before you fulfill the order.

To test fraud analysis on your store you can use the following email addresses to simulate a high, medium, or low risk order:

- shopify.test.high@shopify.com to create high-risk recommendations
- shopify.test.medium@shopify.com to create medium-risk recommendations
- shopify.test.low@shopify.com to create low-risk recommendations

To simulate a risk level, the order must have a total value greater than zero. You must also have the Shopify Payments gateway in test mode to create test orders that simulate risk level. If you use another payment gateway for your test, then your store must be on the Grow plan or higher.

## Overview of the chargeback and inquiry process

*Source: https://help.shopify.com/en/manual/payments/chargebacks/chargeback-process*

When a cardholder has an issue with a charge on their credit card, they can contact their bank to dispute the charge. The bank then makes a chargeback or inquiry.

Chargebacks and inquiries follow a similar process, but an inquiry doesn't take money from you during the time the inquiry is under investigation. Chargebacks, however, take the disputed amount and an additional chargeback fee immediately when the chargeback is requested. If the chargeback is resolved in your favor, then the disputed amount is returned to you.

##### Caution

Shopify isn't liable for chargebacks that occur when using the Shopify platform. Shopify isn't involved in the decision making of chargeback outcomes.

### Chargeback process

Review the following common process for a chargeback:

- The cardholder disputes a credit card charge with their bank.
- The car


# Chargeback Process

dholder's bank sends a chargeback request to the credit card company, and takes the disputed amount and a chargeback fee from you.
- The credit card company asks you for evidence that the charge was valid.
- You gather evidence to figure out whether the charge was valid and add the evidence to the chargeback response. Learn more about adding additional evidence.
- After you complete your chargeback response, you forward it to the credit card company by clicking Submit response.
- The credit card company reviews the evidence. The review can take up to 75 days after the response is submitted.
- The credit card company resolves the chargeback.

If you win the chargeback, then the cardholder's bank returns the disputed amount to you, and Shopify might refund you the chargeback fee depending on your country or region. If the chargeback is a partial win, then the cardholder's bank returns some of the disputed amount to you, and Shopify still might refund you the chargeback fee. If the cardholder wins the chargeback, then the disputed amount and the fee isn't returned to you.

**Note**

When a customer's payment method is located in a different country or region than your store, the chargeback amount is subject to exchange rates at the time of the chargeback. In these cases, you might notice small adjustments to cover any exchange rate fluctuation. These adjustments are separate from the chargeback fee, and can either be more or less than what was originally deducted.

**Chargeback fee**

When a bank sends you a chargeback, they also charge you a processing fee. If the chargeback is resolved in your favor, then Shopify might refund this fee depending on your country or region. The following list provides a breakdown of the processing fee by country or region, and whether the fee is refunded when the chargeback is resolved in your favor:

**Inquiry process**

Review the following common process for an inquiry:

- The cardholder disputes a charge with their bank.
- The car


## Handling Disputes with Your Bank and Credit Card Company

dholder's bank sends an inquiry request to the credit card company. The credit card company doesn't take the disputed amount from you.
- The credit card company asks you for evidence that the charge was valid.
- You gather evidence to figure out whether the charge was valid and add the evidence to the inquiry response. Learn more about adding additional evidence.
- After you complete your inquiry response, you forward it to the credit card company by clicking Submit response.
- The credit card company reviews the evidence. The review usually takes 65 to 75 days after the transaction is made. In some cases, the review can take longer than 75 days.
- The credit card company resolves the inquiry.

If the inquiry is closed in your favor, then no money is taken. If the cardholder's inquiry is closed in their favor, then the credit card company might proceed with a full chargeback and take the disputed amount, plus the additional chargeback fee.

## Insufficient Funds with Shopify Payments

If you're using Shopify Payments and you encounter a situation where your payout lacks sufficient funds for a return, then the outcome varies depending on your store's location:

- Austria, Australia, Belgium, Canada, Czechia, Denmark, Finland, Germany, Ireland, Italy, Netherlands, New Zealand, Portugal, Spain, Sweden, Switzerland, United Kingdom, United States: The balance required for the refund will be debited from your bank account. This debit will occur on a day outside your regular payout schedule.
- All other countries: The remaining amount needed for the refund will be deducted from subsequent payouts until the refunded amount is fully covered.

#### Failed Debit Attempts with Shopify Payments

If the initial debit attempt fails, then a second attempt will be made after 3 business days. If this reattempt also fails, then you will need to change your Shopify Payments bank account or repay the negative balance manually.

## Reasons for a Chargeback or Inquiry

Source: https://hel


## Reasons for a chargeback or inquiry

The type of evidence that you should send to the credit card company to resolve a chargeback or inquiry depends on the reason that the customer gives for the chargeback or inquiry. A customer might dispute a charge for one of the following reasons:

- Fraudulent
- Unrecognized
- Duplicate
- Subscription canceled
- Product not received
- Product unacceptable
- Credit not processed
- General

Learn more about adding additional evidence when resolving chargebacks.

**Tip:** Different types of chargebacks and inquiries can be prevented in specific ways. Learn more about preventing chargebacks and inquiries.

**Caution:** Shopify isn't liable for chargebacks that occur when using the Shopify platform. Shopify isn't involved in the decision making of chargeback outcomes.

### Fraudulent

The chargeback is marked as Fraudulent if the cardholder didn’t authorize the charge. This is the most common reason for a chargeback and can happen if the card was stolen.

To deal with a fraudulent charge, you can try to contact the customer who placed the order. The customer might have forgotten about the purchase, or the purchase might have been made by a spouse, friend, or family member. If the customer agrees that the charge was justified, then you should tell them to contact their bank and say that they want to drop the chargeback. You should still submit evidence to the credit card company, including the statement where the customer said they would drop the charge.

If you think that the customer is mistaken or not telling the truth, then you should submit the following evidence to the credit card company:

- The date and time that the order was fulfilled
- The billing information that the customer used
- The IP address and country used for the order
- Shipping and tracking information for the order

**Tip:** To examine all of your orders before you fulfill them.


# Manual Payment Capture

You can capture payments manually. Capturing an order's payment manually lets you view the full fraud analysis for an order before you make the decision to fulfill the order and accept the payment. By reviewing high-risk orders, you can avoid potential chargebacks. Fulfilling high-risk orders can result in a higher number of chargebacks. If you receive a high number of chargebacks, then payment processing will be deactivated and you might be removed from Shopify Payments.

Credit card companies can reverse funds for stolen cards after orders are fulfilled. Shopify helps you to gather evidence for any disputed charges. However, the decision to reverse funds is made by the bank that issued the credit card, not by Shopify. Shopify doesn't cover charge reversals from banks.

## Unrecognized

The chargeback is marked as Unrecognized when the customer doesn’t recognize the merchant name or location on their credit card statement.

To deal with an unrecognized charge, you should try to contact the customer. Sometimes the customer might have forgotten about the purchase, or the purchase might have been made by a spouse, friend, or family member. If the customer agrees that the charge was justified, then you should tell them to contact their bank and say that they want to drop the chargeback.

You should still submit evidence to the credit card company, including the statement where the customer said they would drop the charge. You could include some of the following pieces of evidence:

- The date and time that you fulfilled the order
- The billing information that the customer used
- The IP address and country used for the order
- Shipping and tracking information for the order

## Duplicate

The chargeback is marked as Duplicate when the customer believes that you charged them twice for the same product or service.

If you didn't charge your customer twice, then you should try to get in touch with them. You can explain to them that the two charges were for separate products or se


## Resolving Chargebacks for Subscription Cancellations

If the customer agrees the charge was justified, advise them to contact their bank to drop the chargeback.

If the customer doesn't drop the chargeback or inquiry after discussion, submit evidence demonstrating the two charges were for separate products or services. This evidence could include:

- An explanation of the reason for the two charges
- Receipts proving the charges were for different products or services
- Communication with the customer detailing the two charges

If you charged a customer twice for the same item, accept the chargeback.

### Subscription Canceled

A chargeback is marked as "Subscription canceled" if the customer believes they were charged for a subscription after it should have been canceled, or if they expected a reminder before each recurring charge but didn’t receive one.

To resolve this, contact your customer. You may be able to clarify the misunderstanding or reach an agreement. If an agreement is reached, instruct the customer to contact their bank to drop the chargeback and provide evidence of the conversation to the credit card company. Refer to resolving a chargeback canceled by the customer for further guidance.

If you believe the customer didn't cancel the subscription before the charge, submit evidence to the credit card company proving the customer canceled after the last charge. This evidence could include:

- Your subscription cancellation policy
- Emails or notifications sent to the customer regarding their cancellation
- An explanation of when and where the customer was informed of the cancellation policy
- For digital products/services: an activity log proving cancellation.


## Product not received

The chargeback is marked as Product not received if the customer believes that they did not receive the goods or services they purchased.

You should try to get in touch with the customer first to figure out the problem. If you can resolve the problem with your customer, then you should tell the customer to contact their bank and say that they want to drop the chargeback. You should also include evidence that the customer agreed to drop the chargeback in the response you send to the credit card company. Refer to Resolve a chargeback canceled by the customer.

If you can't resolve the issue with your customer, then you should submit evidence to the credit card company that proves that the customer received the product or service before the chargeback was made. You could include some of the following pieces of evidence:

- The date and time that you fulfilled the order
- The billing information that the customer used
- Shipping and tracking information for the order
- For a digital product or service: an activity log that proves that the customer accessed the product or service

### Product unacceptable

The chargeback is marked as Product unacceptable if the customer feels that the product was received but was defective, damaged, or not as described.

Contact your customer. If you can resolve the problem with the customer, then you should tell the customer to contact their bank and say that they want to drop the chargeback. You should also send evidence to the credit card company that the customer agreed to drop the charge. Refer to Resolve a chargeback canceled by the customer.

If the customer didn't


# Resolving Chargebacks

Whether you resolve the issue with the customer or not, you should still send any relevant evidence to the credit card company. You could include some of the following pieces of evidence:

- The date and time that you fulfilled the order
- The billing information that the customer used
- Shipping and tracking information for the order
- Descriptions or pictures of the products from your store that prove that they were as described

## Credit Not Processed

The chargeback is marked as Credit not processed if the customer informed you that the purchased product was returned or that the transaction with you was canceled, but you have not yet refunded or credited the customer.

Contact your customer. You can't issue a refund after a chargeback has been made, but you might be able to explain the situation or figure out another way to solve the problem. If the customer asked for an inquiry, then you can issue a refund. If you can resolve the problem with the customer, then you should tell the customer to contact their bank and say that they want to drop the chargeback or inquiry. You should also send evidence to the credit card company that the customer agreed to drop the chargeback. Refer to Resolve a chargeback canceled by the customer.

If you can't resolve the issue, and you think that the chargeback isn't valid, then you should send evidence to the credit card company that you either gave the customer a refund before the chargeback or inquiry was made, or that the customer was not entitled to a refund. You could include some of the following pieces of evidence:

- Your refund and return policies
- An explanation of when and where the customer was informed of the refund policy
- Any emails or notifications you sent to the customer about the refund
- An explanation of why the customer 


## General

A chargeback is marked as General if it doesn't fit into one of the other categories.

To resolve a general chargeback, you should start by trying to contact the customer so you can figure out what the problem is. If you can solve the problem for the customer, then you should tell the customer to contact their bank and say that they want to cancel the chargeback. You should then request that they provide you with a copy of the chargeback withdrawal letter from their bank. After you have evidence of the customer requesting to cancel the chargeback, you will need to submit this letter as evidence in the Chargeback response form on the order. Refer to Resolve a chargeback canceled by the customer.

If the customer doesn't want to drop the chargeback, then you should send evidence to the credit card company that the charge was valid. You could include some of the following pieces of evidence:

- Details about the products that were ordered
- The date and time that the order was fulfilled
- The customer's billing information
- The customer's IP address and country
- Emails or other communication you had with the customer
- USPS/FedEx/UPS or other online tracking or shipping confirmations
- Proof of prior refunds or replacement shipments

## Preventing chargebacks and inquiries

Preventing chargebacks and inquiries: When you let your customers use credit cards on your store, there is a chance of getting chargebacks or inquiries. You can follow some general steps to prevent some chargebacks and inquiries:

- Investigate suspicious orders before you fulfill them.
- Make sure that your contact information is easy to find on your store.
- Respond to customers quickly when they contact you with any problems.
- Inform customers about your store's policies.
- Keep your customers updated throughout the shipping process. Use online tracking and delivery.


## Preventing Chargebacks and Inquiries

Different types of chargebacks and inquiries can also be prevented in specific ways:

- Make sure that your billing statement text is easily recognizable to your customers. You should use your store's name or domain name, so that the customer can recognize it on their credit card bill. If you're using Shopify Payments, then you can set the billing statement text from the Shopify admin.
- Send receipts upon payment to remind your customers what they paid for.
- If you ship physical goods to the United States, the United Kingdom, or Canada, then consider shipping products only for orders that pass an AVS check. You can also contact the customer before shipping to an address that doesn’t pass an AVS check.

- Make sure to edit the billing statement that displays on your customer's credit card bill. You should set it to your store's name or domain so the customer can remember what the purchase was for. If you're using Shopify Payments, then you can set the billing statement text from the Shopify admin.

- If a double charge does happen accidentally, then refund the second charge right away and contact your customer to let them know what happened to prevent a chargeback.
- If different products or services in your store are priced similarly but charged separately (therefore making it easier for a customer to misinterpret multiple transactions as a duplicate charge), then make sure that receipts and product descriptions clearly indicate what each product or service is and that charges are made separately, to set appropriate expectations. Consider also including this context in your store policies or FAQ pages, and on order confirmation emails.

- Cancel your customer's subscriptions right away when they ask, and provide them with a confirmation of the cancellation.
- Make it clear on your sign-up page that your customers are agreeing to a recurring charge, and that you send them a reminder before each charge.
- Add a subscription cancellation policy.


## Resolving a chargeback or inquiry

You can help to resolve a chargeback or inquiry in the following ways:

- Contact the customer to discuss and resolve their issue directly. They can then contact their bank to cancel the chargeback or inquiry.
- Add additional evidence to prove that the charge is valid.
- Accept the chargeback or inquiry when you agree that the cardholder's complaint is valid.

Even when the customer agrees to drop the chargeback or inquiry, you should still submit evidence to prove that the customer has withdrawn their chargeback or inquiry claim.

Note: To manage your chargebacks and inquiries in the Shopify admin, you need to be using Shopify Payments.

Caution: Shopify isn't liable for chargebacks that occur when using the Shopify platform. Shopify isn't involved in the decision making of chargeback outcomes.

Contacting the customer: You can talk to the customer who made the order by phone or email to try to resolve the issue. If your customer agre


## Adding additional evidence

After the cardholder's bank makes a chargeback or inquiry, you have a limited time to submit evidence that the charge was valid. The amount of time that you have to submit evidence depends on the credit card company and the reason for the chargeback.

The type of evidence that you should submit depends on the reason that the cardholder asked for a chargeback or inquiry. Keep your evidence relevant and to the point, and consider including the following information:

- Proof of customer authorization
- Service provided
- Item delivery
- Terms of service and refund policy
- Any other recommended evidence based on the reason for the chargeback or inquiry

If you're adding any document or images, then make sure you have formatted them clearly so that they can be viewed without zooming or cropping. High-contrast images that can be printed clearly in black and white are recommended as many banks receive chargeback evidence through fax machines. Links aren't recommended to send as evidence.

If you use Shopify Payments, then Shopify tools automatically populate available data, which is used to automatically send a response to the credit card company for you on the due date. You can add additional evidence to the response before the due date. The due date is 7 to 21 days after the chargeback or inquiry is filed. For "product not received" disputes, Shopify includes AI-generated insights in the evidence submitted to help support your case. You can opt out of including these insights.


# Accepting the chargeback or inquiry

In some cases, you might decide that a chargeback or inquiry is justified. In these cases, you can accept the chargeback or issue a refund to end an inquiry.

## Accepting a chargeback

If you think that a chargeback is justified, then you can accept a chargeback either by not submitting any evidence or by opening the evidence submission form. The disputed amount is returned to the customer, and you aren't refunded for the chargeback fee.

## Issuing a refund to end an inquiry

If you think that the reason behind an inquiry is justified, then you can issue a full refund for the order, as no funds are taken by the credit card company during an inquiry. If you issue a partial refund, then a full chargeback can still occur. If you issue a full refund, then the cardholder can't initiate a chargeback. You should also submit evidence that proves you've refunded the customer.

### Note

You can't issue a refund after a cardholder initiates a chargeback. If you determine that a refund is warranted for an open chargeback, then the cardholder must first drop the chargeback, and then you can provide a refund. Refer to Resolve a chargeback canceled by the customer.

### Resolve a chargeback canceled by the customer

Even when a cardholder has already contacted their bank to cancel the chargeback, the dispute pr


## Chargeback Withdrawal Process

The chargeback process often involves multiple banking entities, meaning the chargeback can remain active in your Shopify admin. It's crucial to submit evidence in all chargeback cases, even if your customer claims to have canceled the chargeback.

You'll need a withdrawal letter from the customer, which you'll submit as evidence to the banking entities before the chargeback resolves in your admin.

### Caution

There's no guarantee of a favorable resolution, so submitting as much evidence as possible is always recommended.

### Steps:

- The cardholder must request a withdrawal letter from their credit card company and send it to you. The documentation must meet these requirements:
    - Be on official bank letterhead.
    - Display the case number.
    - Confirm the original charge date and amount.
    - Confirm your shop/business name.
    - Confirm the chargeback has been canceled.
    - Confirm funds have been re-debited from the customer's account.
    - Confirm funds have been returned to you, the merchant.
- Submit this letter as dispute evidence within the Chargeback responsesubmission form on the order. If the deadline has passed, refer to lost chargebacks.
- Wait for the banking entities to review and update the chargeback. This can take 30-90 days or sooner, depending on the banks' processes.

If your customer agreed to cancel the chargeback in exchange for a refund, keep them informed during this period. Reassure them that official resolution is needed before issuing a refund.

After the chargeback is resolved, you can refund the order. Let the customer know this is the normal process.


# Chargeback and Fraud Prevention

## Chargeback Status

It takes 5-10 business days for the bank to process a refund.

#### Chargeback Listed as Lost or Under Review

If the deadline to submit evidence has passed, the chargeback status might display as Lost or Under review. When the customer has canceled the chargeback and provided you the chargeback withdrawal documentation, contact Shopify Support for next steps.

If you're using Shopify Payments, you can submit evidence up until the due date listed on the chargeback. When the due date has passed, you can't submit further evidence. The result of the chargeback is final and it's not possible to request another review. Learn more about chargebacks and disputes with Shopify Payments.

##### Note

Businesses in France using Shopify Payments must wait for the chargeback status to update on its own.

## Fraud Prevention

*Source: https://help.shopify.com/en/manual/payments/fraud-prevention*

### Fraud Control App

*Source: https://help.shopify.com/en/manual/payments/fraud-prevention/fraud-control-app*

## Fraud Control App

The Fraud Control app creates and displays a dashboard in your Shopify admin that displays analytics related to fraud or potential fraud on your store. This dashboard provides details on chargebacks, Shopify Protect, orders canceled due to fraud, and the general level of risk your store is exposed to.

You can install Fraud Control from the Shopify App Store. The Fraud Control app doesn't conflict with third-party fraud control applications, and doesn't affect your usage of other fraud apps.

Fraud Control is available to all store plans in locations where Shopify Payments is available. Some data isn't available unless you use Shopify Payments as your payment processor.

##### Caution

The Fraud Control app doesn't guarantee coverage against chargebacks. It provides insight into potential fraud, but doesn't actively protect against it. You are solely responsible for any costs that result from c


```markdown
## Fraud Control dashboard

After you install the Fraud Control app, you can view your dashboard by going in your Shopify admin to Apps > Fraud Control. The Fraud Control dashboard displays information on your level of risk due to fraud, including the following:

- Acceptance rate: The percentage of all orders in your chosen date range that are marked as low-risk or medium-risk by Shopify’s fraud analysis.
- High risk orders: The percentage of all orders in your chosen date range that are marked as high-risk by Shopify’s fraud analysis.
- Fraudulent chargebacks: The percentage of all chargebacks in your chosen date range that are marked as fraudulent.
- Shopify Protect protection: The total value of all orders in your chosen date range that are protected from fraudulent chargebacks by Shopify Protect. This data is delayed by ten days to allow for fulfillment requirements to be met.
- Shopify Protect coverage: The total value of all orders in your chosen date range that have been disputed and are protected by Shopify Protect.
- Orders canceled due to fraud: The total value of all orders in your chosen date range that have been refunded by staff members or apps as a result of fraudulent activity.

If your store doesn't use Shopify Payments, then you have access only to data for Acceptance rate, High risk orders, and Orders canceled due to fraud.

The dashboard also displays whether these values have changed when compared to a selected comparison period.

If you are using Shopify Payments, then you can access your store's chargeback health status. The following levels are based on standards set by credit card companies:

- Good standing: This status indicates that the number of chargebacks in your store is less than 0.4% of the total number of orders. Your store's level of risk is below average.
- At risk: This status indicates that the number of chargebacks in your store is between 0.4% and 0.6% of the total number of orders.
```

# Fraud Control

Your store's level of risk is average, and might indicate that your store is at risk due to fraudulent activity.

- Elevated risk: This status indicates that the number of chargebacks in your store is more than 0.6% of the total number of orders. Your store's level of risk is higher than average, and might indicate that your store is at more risk than it should be.

To open an expanded view of any of these sections, click the chart icon in the section that you want to review.

## Filter by date

You can choose the date range that you want information for. The default date range is 30 days.

### Steps:

- From your Shopify admin, go to Apps > Fraud Control.
- Click the date indicator.
- Choose the date range: Click a date range option. Choose a custom date range by selecting a start date and end date.
- Click Apply.

From your Shopify admin, go to Apps > Fraud Control.

Click the date indicator.

Choose the date range:

Click Apply.

## Comparison date range

The comparison date range is displayed next to the date range. The Fraud control app compares your current data to the data from the previous period of the same length.

For example, on May 8, 2023 you select Last 90 days as your date range. The data displayed on the dashboard is from February 7, 2023 to May 7, 2023. The comparison date range is the previous 90 days, from November 10, 2022 to February 6, 2023.

The comparison date range is determined by the date range that you select for your data, and can't be changed. However, if you want, you can remove the comparison.

### Remove comparison date range

- From your Shopify admin, go to Apps > Fraud Control.
- Click the Comparedate range.
- Click No comparison.

From your Shopify admin, go to Apps > Fraud Control.

Click the Comparedate range.

Click No comparison.

## Fraud Control checkout rules

Fraud Control checkout rules allow you to filter and block potentially-fraudulent orders. Based on a set of rules that you define, the app will block checkouts from be


## Fraud Control Checkout Rules

Fraud Control checkout rules can help to protect your business in several ways:

- Add extra protection above and beyond what the built-in fraud analysis provides.
- Create filters for emails.
- Create filters for address attributes.
- Create filters for IP addresses.

**Note:** Fraud Control checkout rules are only available for merchants using Shopify Payments.

**Set up rules:** Rules need to be created carefully to make sure that they block fraud, but avoid blocking legitimate checkouts. These rules don’t guarantee that chargebacks won’t happen or guarantee against chargebacks on the store.

**Caution:** Use caution when setting up rules to ensure that legitimate traffic is not prevented from checking out.

**Steps:**

- From your Shopify admin, go to Apps > Fraud Control.
- Click Rules.
- Click Create rule.
- On the New Rule page, configure your rule in the Checkout conditions section. Every rule can be made up of one or more checkout conditions. For example, you can use both IP address as well as ZIP code to make a rule that will block orders with those specific conditions.
- The Rule name will update based on the checkout conditions used and cannot be edited.
- Once you’ve added all the fields you can click Save.
- This will automatically enable and activate the rule.
- (Optional) You can add notes or a description of the rule.

From your Shopify admin, go to Apps > Fraud Control.

Click Rules.

Click Create rule.

On the New Rule page, configure your rule in the Checkout conditions section. Every rule can be made up of one or more checkout conditions. For example, you can use both IP address as well as ZIP code to make a rule that will block orders with those specific conditions.

The Rule name will update based on the checkout conditions used and cannot be edited.

Once you’ve added all the fields you can click Save.

This will automatically enable and activate the rule.

(Optional) You can add notes or a description of the rule.


# Managing Fraud Control Rules

- From the Rules page, click the checkbox next to the rules you want to deactivate or delete.
- Click "Delete" or "Deactivate" to immediately deactivate or delete the rule.

## Fraud Control Checkout Rules FAQ

- Can Fraud Control checkout rules prevent fraud entirely?
- Does a customer know that their order is matching a rule set in Fraud Control?

### Can Fraud Control checkout rules prevent fraud entirely?

No. Fraud Control cannot guarantee you'll never receive a fraudulent order. It cannot predict whether a checkout is fraudulent unless it matches a rule you create. If possible, review an order's fraud analysis before fulfilling it.

### Does a customer know that their order is matching a rule set in Fraud Control?

No. Fraud Control doesn't notify customers if their order appears fraudulent. A blocked checkout will receive an error message, instructing the buyer to contact the store owner. Blocked checkouts appear in the abandoned checkouts section of your store.

## Shopify Flow

You can use automated actions in Shopify Flow to reduce the time spent managing fraudulent activity. From the Fraud Control app page, you can install pre-made Shopify Flow templates:

- Manually capture the payment of high-risk orders: This template stops automatic payment capture for orders with a "High" risk level.
- Cancel and restock high-risk orders: This template cancels high-risk orders, returns items to inventory, and notifies the customer of the cancellation.
- Cancel orders from bad email addresses: This template tags and cancels orders placed from email addresses used for past fraudulent orders.
- Restrict orders from customers to five a day: This template cancels all orders from a customer exceeding five orders per day.





## Preventing fraud

Your Shopify store provides you with information and tools to help you review and prevent potential fraudulent activity. For example, Fraud analysis uses machine learning to flag suspicious orders, helping you decide which orders to fulfill. You can also use features such as Shopify Protect, card testing protection, and proxy detection to reduce your exposure to fraud and help you decide if you should cancel and refund an order. If you use Shopify Payments, then you have access to additional fraud prevention features such as dynamic 3D Secure checkout and dispute management.

A transaction that isn't authorized by a customer is referred to as fraudulent. A fraudulent transaction can result in a chargeback, that can cause you to lose money. Shopify's built-in fraud analysis uses machine learning algorithms to help bring suspicious orders to your attention. You can investigate a suspicious order in several ways.

Understanding how to identify and respond to fraudulent transactions is essential for protecting your business. You can review customer information such as IP addresses, email addresses, and billing information to help determine whether an order is legitimate.

- Notify your team of a chargeback: This template sends an internal email to staff members if a chargeback is received by your store.
- Get notified of high-risk orders: This template sends an internal email to staff members if a high-risk order is received before the payment is captured.
- Get notified of "return abuse" customers: This template adds tags to an order and sends an internal email to staff members if the order is placed by a customer that has made multiple returns.

If you have experience with creating workflows in Shopify Flow, then you can customize these templates to suit your needs, or create your own risk management workflow.

*Source: https://help.shopify.com/en/manual/payments/fraud-prevention/preventing-fraud*


# Fraud prevention tools in Shopify

Review the following to learn more about various fraud prevention features and tools in Shopify. You can use them to reduce fraud and its impact on your store.

## Reviewing customer information

Shopify’s fraud analysis lets you review customer details and provides information about potentially suspicious information on your orders. The following are customer details you can review to help you decide when an order is suspicious and should be cancelled.

### Verify the internet protocol (IP) address

The IP address that an order was placed from can indicate potential fraud. Review the following considerations when reviewing the customer’s IP address:

- Is the customer's IP address located in a different general area from where they claim to be?
- Is the IP address for a web hosting company?
- Is the IP address a proxy service IP address?

If any of these statements are true, then you need to contact the customer to verify the authenticity of the order.

You can use the following free tools to quickly determine the geographical location, internet service provider (ISP), and other information about a specific IP address:

- http://www.whatismyip.com/ip-tools/ip-address-lookup
- http://www.ip2location.com
- http://www.infosniper.net

You can find the IP address that's associated with the order in the fraud analysis section of the order detail page.

### Call the phone number on the order

Calling the customer is always a good idea. You can also use a service such as 411.com to make sure the phone number is located in the same area code as the billing address. Fraudulent customers often use invalid p

# Identifying Fraudulent Orders

Searching for the email address on Google or another search engine can help you determine whether the email address was used in documented fraud attempts. You might also be able to find social media posts or other information that ties the customer to the email address.

## Reviewing Shipping Details

Shopify's fraud analysis tools highlight any issues with an order's shipping details that could be potential fraud. The following are shipping details you can review to help you decide when an order is suspicious and should be cancelled.

### Billing and Shipping Addresses

Bad actors can provide a shipping address that doesn't match the billing address. You can use Google Maps to map out addresses and visualize the distance between them. If the distance between two addresses is significant (different continents, for example), then the order is potentially fraudulent. Keep in mind that legitimate shoppers sending a gift or buying on behalf of someone else might have different addresses.

### Multiple Orders Using Different Billing Addresses for the Same Shipping Address

If there are multiple orders with different billing addresses located in different states, with different names, but sharing the same shipping destination, then this can be a sign of fraudulent orders. Carefully review the order details, and contact the customers using the information provided at checkout.

#### Tip

When you use Shopify Payments, you aren't charged third-party transaction fees for orders that are processed through Shopify Payments, Shop Pay, Shop Pay Installments, and Paypal Express. Learn more about determining your eligibility for Shopify Pay.


## Getting paid

All Shopify-supported payment methods rely on third-party providers to process your transactions. These providers might charge extra fees, as well as enforce rules about what products you can sell using their service. When you set up a payment method, check with the company providing the service to make sure you understand their rules and fees.

### How you get paid

When you set up a payment provider to accept credit card payments, each payment must be processed, so there is usually a delay between when the customer pays for their order and when you receive the payment. After the payment is processed, the purchase amount will be transferred to your merchant account.

Other payment providers, such as PayPal Express Checkout, will have their own ways of getting funds from your customer to you. Check with the service you're using to find out how they will pay you. You can accept manual payments outside of your online checkout, such as money orders or bank transfers. 

Transaction fees are charged for all processed payments made through a third-party payment provider, and aren't returned to you when you issue a refund. You can change your payment capture settings to prevent automatic payment capture for certain orders and reduce the potential impact of the transaction fees for fraudulent orders to your business.

Review the following alternatives to automatically capturing payments:

- Adjusting your Payment capture settings to capture payments manually.
- Using a manual payment method, such as a bank deposit or cash on delivery (COD).

Manually capturing payments adds an additional step in your order fulfillment workflow, but gives you greater control over capturing payment for specific orders. You can assess the potential cost of transaction fees and the time it adds to your fulfillment workflow to determine what is right for your business.


## Shopify Payments and Payouts

If you use Shopify Payments as your payment provider, you'll be charged third-party transaction fees for all orders that aren't brokered financially by Shopify. This includes all orders that go through Shopify's checkout system.

If your store has Shopify Payments activated, then you receive payments through Shopify Payouts when a customer pays using Shopify Payments and specific accelerated checkouts. If customers pay using third-party payment gateways, then your payout information isn't displayed in your Shopify admin.

### How often you get paid

If you use Shopify Payments, then you can check your pay period to view when you receive payouts from credit card orders. Other payment providers have their own rules on when you receive payouts for credit card orders. Check with your provider to find out how often you will be paid.

After the payout is sent, it might not be received by your bank right away. It can take a few days after the payout is sent for it to be deposited into your bank account. Check with your bank if you find your payouts are being delayed.

If you change banks or if your bank account details change, then you can update the information in your Shopify Payments settings. Learn more about editing your bank account information.

#### Shop Pay Installments

To streamline your payout process, Shop Pay Installments payouts might be included with your Shopify Payments payouts. This feature is currently in early access so isn't available to all merchants. Learn more about Shop Pay Installments payouts with Shopify Payments.

After you've captured the payment for an order placed using Shop Pay Installments, you'll receive full payment for your order within 1 to 3 business days, excluding the fee incurred for using Shop Pay Installments. The Shop Pay Installments fee includes the standard Shopify Payments credit card rate. You don't have to collect payments from your customers.

You get paid by Affirm and your pay


## How much you get paid

You can be charged several third-party transaction fees for online transactions. For credit card transactions, the issuer, the acquirer, and the credit card company all charge a small fee for using their services.

You aren't charged third-party transaction fees for orders processed through Shopify Payments. You pay credit card processing fees, depending on your Shopify subscription plan. If you're using a third-party payment provider with Shopify, then you're charged a third-party transaction fee.

## How a credit card payment gets processed

When a customer pays for their online order using a credit card, the payment has to be processed before the funds are added to your merchant account. Credit card processing is done for you by your payment provider. This process has the following stages:

- Authorization
- Capture
- Clearing
- Funding

### Authorization

The customer uses their credit card to pay for the order on your store. The payment provider you've set up checks with the issuer to make sure the credit card is valid. If the card is valid and has enough funds, then the issuer authorizes the payment. No funds are transferred at this stage.

### Capture

After the payment is authorized, the payment has to be captured. When a payment is captured, details about the payment are sent to the acquirer.

### Clearing

The acquirer reviews the payment details, and then requests the necessary funds from the company that processes the customer's credit card.

The credit card company sends the transaction information to the issuer. The issuer subtracts a small fee from the total transaction amount, and then sends the remaining amount back to the credit card company. The card company subtracts their fee, and then sends the remaining amount to the acquirer.


# Funding

The acquirer subtracts a small fee from the amount, and then transfers the final amount to your merchant account.

## Manual payment methods

### Email money transfers

Note: Email money transfers are available only to merchants in Canada.

If your store is in Canada, then you can let your customers pay with an email money transfer instead of with a credit card. Canadian customers can use an email money transfer service like Interac to securely pay for their order.

At checkout, you give the customer your email address and a secret question and answer that they use as a password for the money transfer. When your customer makes the email money transfer, they need to enter the secret question and answer. Then, you enter the secret answer when you accept the money transfer.

The customer goes to their online banking account and sends you the email money transfer. Then, you get an email with instructions on how to transfer the money to your account. After you accept the transfer, you can mark the order as paid in the Shopify admin.

### Set up email money transfers

- From your Shopify admin, go to Settings > Payments.
- Under Manual payment methods, select Create custom payment method from the Manual payment methods drop-down menu.
- In Custom payment method name, enter a name for the payment method.
- In Additional details, enter any information that you want shown next to this method at checkout. For example, the email address that you want the customer to send the money to and the secret question and answer that you want them to use.
- In Payment instructions, enter the instructions that you want the customer to see on the order confirmation page. Include the email address that you want the customer to send the money to and the secret question and answer.


## Create a Custom Payment Method

From your Shopify admin, go to Settings > Payments.

Under Manual payment methods, select Create custom payment method from the Manual payment methods drop-down menu.

In Custom payment method name, enter a name for the payment method.

In Additional details, enter any information that you want shown next to this method at checkout. For example, the email address that you want the customer to send the money to and the secret question and answer that you want them to use.

In Payment instructions, enter the instructions that you want the customer to see on the order confirmation page. Include the email address that you want the customer to send the money to and the secret question and answer that you want them to use.

Click Activate.

From the Shopify app, tap > Settings.

In the Store settings section, tap Payments.

Under Manual payment methods, select Create custom payment method from the Manual payment methods drop-down menu.

In Custom payment method name, enter a name for the payment method.

In Additional details, enter any information that you want shown next to this method at checkout. For example, the email address that you want the customer to send the money to and the secret question and answer that you want them to use.

In Payment instructions, enter the instructions that you want the customer to see on the order confirmation page. Include the email address that you want the customer to send the money to and the secret question and answer that you want them to use.

Click Activate.

From the Shopify app, tap > Settings.

In the Store settings section, tap Payments.

Under Manual payment methods, select Create custom payment method from the Manual payment methods drop-down menu.

In Custom payment method name, enter a name for the payment method.

In Additional details, enter any information that you want shown next to this method at checkout. For example, the email address that you want the customer to send the money to.


## Create a Custom Payment Method

To create a custom payment method:

- From the Shopify app, tap Settings.
- In the Store settings section, tap Payments.
- Under Manual payment methods, select Create custom payment method from the Manual payment methods drop-down menu.
- In Custom payment method name, enter a name for the payment method.
- In Additional details, enter any information that you want shown next to this method at checkout. For example, the email address that you want the customer to send the money to and the secret question and answer that you want them to use.
- In Payment instructions, enter the instructions that you want the customer to see on the order confirmation page. Include the email address that you want the customer to send the money to and the secret question and answer that you want them to use.
- Click Activate.

When your customers are checking out on your store, they see the name of your payment method and the instructions to complete the email m


## Collecting and recording partial payments

This feature is available to stores on the Shopify Plus plan.

You can collect and record multiple partial payments for orders with payment terms in your Shopify admin. With partial payments you can offer flexible payment options to your customers, let your customers pay with multiple payment methods on a single order, and collect deposits or upfront payments. You can collect or record partial payments using the following payment methods:

- vaulted credit card (for B2B customers)
- new credit card
- manual payment, such as a bank deposit

When you collect or record a partial payment, you can choose whether to collect a fixed amount or a percentage-based amount. After you record a partial payment for an order, the order status changes to Partially paid and the payment is reflected for your customer in their customer account.

If you create a draft order with payment terms, then it's eligible for partial payments. You don't need to specify the expected payment method when creating a draft order. You can specify the payment method when recording the payment on the order.

### Collect a partial payment using a vaulted credit card

If you use B2B, then you can collect a partial payment using vaulted credit cards associated with company locations.

##### Steps:

- From your Shopify admin, go to Orders.
- Click the order that you want to collect a partial payment for.
- Click Collect payment, and then select the vaulted credit card that you want to charge.
- In the Amount section, select Fixed amount or Percentage, and then enter the amount that you want to charge your customer.
- Click Charge.



## Collect a partial payment using a vaulted credit card

Click the order that you want to collect a partial payment for.

Click Collect payment, and then select the vaulted credit card that you want to charge.

In the Amount section, select Fixed amount or Percentage, and then enter the amount that you want to charge your customer.

Click Charge.

## Collect a partial payment using a new credit card

- From your Shopify admin, go to Orders.
- Click the order that you want to collect a partial payment for.
- Click Collect payment > Enter credit card.
- In the Amount section, select Fixed amount or Percentage, and then enter the amount that you want to charge your customer.
- In the Card number section, enter the credit card details.
- In the Billing address enter the billing details or select Same as shipping address.
- Click Charge.

## Record a manual partial payment

You can record a manual partial payment, such as a bank deposit or cash on delivery. Manual payments aren't captured by Shopify.

If you have manual payment methods configured, then you can select the payment method that you want to record for the partial payment.

##### Steps:

- From your Shopify admin, go to Orders.
- Click the order that you want to record a partial payment for.
- Click Collect payment > Record payment.
- In the Amount section, select Fixed amount or Percentage, and then enter the amount that you charged your customer.
- In the Method section, select a manual payment method that you want to record for the partial payment.
- Click Record payment.


## Payment authorization and capture

When payment is captured, your customer is charged. By default, credit card payments and some additional methods of payment are captured automatically, but if it suits your business better, then you can change your store setting to capture payments manually.

In the credit card payment process, payments are authorized and then they must be captured within an authorization period. Capturing a payment sends credit card information to the customer’s bank for processing.

Additional payment methods are processed differently than credit cards, but many providers support manual and automatic payment capture. If your store is set up to capture payments manually, but you add an additional payment provider that doesn't support manual payments, then payments on orders processed by that provider are captured automatically, not manually.

If you use Shopify Payments, another credit card payment provider, or providers for additional payment methods, then you need to decide how to capture payment from your customers. Payments can be captured in the following ways:

- Automatically at checkout: Payment is captured at the time of sale or, in the case of additional payment methods, when the provider completes payment processing. Automatic payment capture at checkout is the default setting. This option saves you time when processing orders and is used by most merchants.
- Automatically when order is fulfilled: Payment is Authorized at checkout and is automatically captured when the entire order is fulfilled before the payment authorization period expires.





# Payment Capture Methods

You need to capture payment before the authorization expires or at an earlier time, then you can capture the payment manually. You can also set a notification email to warn you 1 day before an authorization expires.

- **Automatically capture per fulfillment (Shopify Plus plan only):** Payment is Authorized at checkout and payment is automatically captured when line items are fulfilled. This payment capture method is available instead of Automatically when order is fulfilled. If you need to capture payment before the authorization expires or at an earlier time, then you can capture the payment manually. You can also set a notification email to warn you 1 day before an authorization expires.
- **Manually:** When an order's payment status is Authorized, you need to capture payment before you're paid for the order. Credit card payments must be captured within the authorization period. Capturing payment manually adds a delay and an extra step to your order processing workflow. You might set up manual payment for the following reasons:
    - Reviewing the fraud analysis of an order before deciding to capture the transaction or cancel the order.
    - Complying with an accounting standard that requires capturing payment upon fulfillment.
    - Complying with a local regulation that prescribes online merchants must offer at least one payment method that allows your customer to pay for the order upon delivery.
    - Capturing multiple payments using a supported payment provider.
    - Using a third-party app that automatically captures payment. Using an automatic payment capture setting in Shopify and a third-party app for automatically capturing payment can lead to potential conflicts and unexpected behavior.

**Caution:** Payment capture settings apply only to orders that are placed in your online store. POS orders aren't affected.

## What is a credit card authorization period?

All credit card payment providers have an authorization period to allow a charge to be made to a customer's credit card. The authorization process

# Authorization and Payment Capture

First checks that the credit card is valid, and then that the card has enough funds on it for the transaction.

The authorization period ends after a certain amount of time. The length of the authorization period depends on your credit card payment provider. You need to capture a payment within the authorization period to collect money for your order.

Shopify Payments provides an authorization period of 7 days.

When you capture a payment made in a foreign currency, the amount is converted using the current conversion rate and not the rate at the time of authorization. The amount that is authorized is the maximum amount that you can capture. Manually capturing a credit card payment creates a time gap between when the credit card was authorized and when the payment is captured. This means that you might lose money depending on currency fluctuations.

## Authorization Holds on Customer Bank Statements

When a payment is authorized, the customer's bank might display a pending charge or hold on their account. This hold might display on the customer's bank statement up to 30 days after the original authorization, even if the payment was captured or the order was canceled. The timing depends on the customer's bank and card issuer.

If a customer asks about an unexpected charge and you've confirmed that they have a previous order with your store, then you can explain that this is a temporary authorization hold that their bank will release.

## Extended Authorization Periods

### Plan Requirement

Extended authorization periods are available only to stores on the Shopify Plus plan that use Shopify Payments.

Merchants that use the Shopify Plus plan have extended authorization periods when certain credit cards are used at checkout.

Extended authorization periods differ depending on the issuing bank of a credit card. Some cards might not support extended authorization periods, so you should monitor your Orders page for expiring authorizations.





# Automatic Payment Capture

If you capture a payment after the standard 7 day period, a 1.75% charge applies to the transaction in addition to standard credit card fees.

If you have a payment that wasn't captured within 7 days and you don't want to incur this fee, cancel the order and create a new one. The authorization expiry date displays on the Orders page.

### Caution

To avoid extra charges, ensure that you capture payments within 7 days. Authorization periods and third-party transaction fees are subject to change.

## Set up automatic payment capture at checkout

Automatic payment capture at checkout is activated by default for new stores. If you're capturing payment manually but want to change the setting for your store, you can activate automatic payment capture.

When automatic payment capture at checkout is activated, customers that pay with credit cards are automatically charged at the time of sale, and customers that pay with some additional payment methods are charged when the provider completes processing.

### Note

If you allow customers to purchase a product that isn't available, you need to refund the order.

### Note

If you use a third-party app that automatically captures payments, set up manual payment capture in your Shopify admin. Using an automatic payment capture setting in Shopify and a third-party app for automatically capturing payment can lead to potential conflicts and unexpected behavior.

### Steps:

- From your Shopify admin, go to Settings > Payments.
- In the Payment capture method section, select Automatically at checkout.
- Click Save.

From your Shopify admin, go to Settings > Payments.

In the Payment capture method section, select Automatically at checkout.

Click Save.

- From the Shopify app, tap > Settings.
- In the Store settings section, tap Payments.
- In the Payment capture method section, select Automatically at checkout.
- Tap Save.

From the Shopify app, tap > Settings.

In the Store settings section, tap Payments.

In the Payment capture method section, select Automatically at checkout.





## Set up automatic payment capture at fulfillment

When automatic payment capture at fulfillment is activated, the payment for the order is Authorized at checkout. Payment is captured automatically when the entire order is fulfilled within the authorization period. Automatic capture at fulfillment only applies to orders placed after the feature is activated. Any orders that are already in progress won't have automatic capture at fulfillment.

If you need to capture payment before the authorization expires or at an earlier time, then you can capture the payment manually.

**Note**

If you use a third-party app that automatically captures payments, then set up manual payment capture in your Shopify admin. Using an automatic payment capture setting in Shopify and a third-party app for automatically capturing payment can lead to potential conflicts and unexpected behavior.

**Limitations**

Automatic capture at fulfillment has the following limitations:

- Payment can only be captured within the authorization period.
- The entire order must be fulfilled for automatic capture. Partially fulfilled orders won't be captured.
- Your payment provider must support authorization periods.
- Orders and draft orders with B2B customers or from the B2B checkout must be manually captured when they don't have a valid authorization and 'due on fulfillment' payment terms.
- This feature isn't compatible with fulfillment apps that require a paid order status before starting the fulfillment process.

**Steps:**

- From your Shopify admin, go to Settings > Payments.
- In the Payment capture method section, select Automatically at checkout.
- Tap Save.

- From the Shopify app, tap > Settings.
- In the Store settings section, tap Payments.
- In the Payment capture method section, select Automatically at checkout.
- Tap ✓.

- From the Shopify app, tap > Settings.

- In the Store settings section, tap Payments.

- In the Payment capture method section, select Automatically at checkout.

- Tap ✓.


## Payment Capture Method

To automatically capture payments when the entire order is fulfilled:

- From your Shopify admin, go to Settings > Payments.
- In the Payment capture method section, select Automatically when the entire order is fulfilled.
- Optional: To receive a warning message about expiring payment authorizations at your Shopify account email address, select Send a warning 1 day before an authorization expires.
- Click Save.

- From the Shopify app, tap > Settings.
- In the Store settings section, tap Payments.
- In the Payment capture method section, select Automatically when the entire order is fulfilled.
- Optional: To receive a warning message about expiring payment authorizations at your Shopify account email address, select Send a warning 1 day before an authorization expires.
- Tap Save.

- From the Shopify app, tap > Settings.
- In the Store settings section, tap Payments.
- In the Payment capture method section, select Automatically when the entire order is fulfilled.
- Optional: To receive a warning message about expiring payment authorizations at your Shopify account email address, select Send a warning 1 day before an authorization expires.
- Tap ✓.

From the Shopify app, tap > Settings.

In the Store settings section, tap Payments.

In the Payment capture method section, select Automatically when the entire order is fulfilled.

Optional: To receive a warning message about expiring payment authorizations at your Shopify account email address, select Send a warning 1 day before an authorization expires.


# Automatic Payment Capture per Fulfillment

## Plan requirement

Automatic capture per fulfillment is available only on the Shopify Plus plan.

When automatic payment capture per fulfillment is activated, payment for the order is authorized at checkout.

Payment is captured automatically for line items and applicable taxes when they're fulfilled within the authorization period. Any remaining payment amount, such as shipping, fees, and duties, are automatically captured when the entire order is fulfilled within the authorization period. Automatic payment capture per fulfillment only applies to orders placed after the feature is activated.

If you need to capture payment before the authorization expires or at an earlier time, then you can capture the payment manually.

## Note

If you use a third-party app that automatically captures payments, then set up manual payment capture in your Shopify admin. Using an automatic payment capture setting in Shopify and a third-party app for automatically capturing payment can lead to potential conflicts and unexpected behavior.

#### Limitations and requirements

Automatic capture per fulfillment has the following limitations:

- Payment can only be captured within the authorization period.
- Your payment provider must support authorization periods and multiple captures of an authorization.
- Payment is due when the entire order is fulfilled instead of per fulfillment in the following scenarios: You've added Due on fulfillment payment terms to an order. The order was placed by a B2B company with location payment terms set to Due on fulfillment.
- Orders created from B2B checkout without Due on fulfillment payment terms must be manually captured.
- Automatic capture per fulfillment isn't compatible with fulfillment apps that require a paid order status before starting the fulfillment process.
- Not all payment methods support capturing multiple partial payments.





## Capture per Fulfillment

Discounts for capture per fulfillment are applied in the following ways:

- Item level discounts are already included in the item's subtotal and are accounted for in each fulfillment.
- Order level discounts are deducted from the order total, and evenly spread across each fulfillment.
- Shipping discounts are captured during the final fulfillment.

The automation for capture per fulfillment is removed in the following use scenarios:

- fulfillment is cancelled
- payment is manually captured
- an item is returned
- the order is partially or fully refunded

### Steps:

- From your Shopify admin, go to Settings > Payments.
- In the Payment capture method section, select Automatically when fulfilling.
- Select Capture payment per fulfillment.
- Optional: To have a message about the expiration of payment authorization sent to your Shopify account email address, select Send a warning 1 day before an authorization expires.
- Click Save.

From your Shopify admin, go to Settings > Payments.

In the Payment capture method section, select Automatically when fulfilling.

Select Capture payment per fulfillment.

Optional: To have a message about the expiration of payment authorization sent to your Shopify account email address, select Send a warning 1 day before an authorization expires.

Click Save.

- From the Shopify app, tap > Settings.
- In the Store settings section, tap Payments.
- In the Payment capture method section, select Automatically when fulfilling.
- Select Capture payment per fulfillment.
- Optional: To have a message about the expiration of payment authorization sent to your Shopify account email address, select Send a warning 1 day before an authorization expires.
- Tap Save.

From the Shopify app, tap > Settings.

In the Store settings section, tap Payments.

In the Payment capture method section, select Automatically when fulfilling.

Select Capture payment per fulfillment.

Optional: To have a message about the expiration of payment authorization sent to your Shopify account email address, select Send a warning 1 day before an authorization expires.





## Set up manual payment capture

When manual payment capture is activated, customers that pay for orders in your online store with credit cards and some additional payment methods aren't automatically charged at the time of sale. To get paid, you need to capture payment manually within the authorization period.

You can manually capture the full amount for the order, or a partial payment. You can capture multiple partial payments when you use a third-party payment provider that supports that functionality, or you're on Shopify Plus.

Activate manual payment capture if it suits your business better than automatic payment capture.

**Caution**

You need to capture payment for an order before the authorization period ends to receive any money from that order.

**Steps:**

- From your Shopify admin, go to Settings > Payments.
- In the Payment capture method section, select Manually.
- Optional: If you use Shopify Payments and you want to receive emails before the authorization period for each order ends, then select Send a warning 1 day before an authorization expires.


## Manually Capture Payments

If you select this option but you don't use Shopify Payments, then you don't receive warning emails.

- Click Save.

From your Shopify admin, go to Settings > Payments.

In the Payment capture method section, select Manually.

Optional: If you use Shopify Payments and you want to receive emails before the authorization period for each order ends, then select Send a warning 1 day before an authorization expires. If you select this option but you don't use Shopify Payments, then you don't receive warning emails.

Click Save.

- From the Shopify app, tap > Settings.
- In the Store settings section, tap Payments.
- In the Payment capture method section, select Manually.
- Optional: If you use Shopify Payments and you want to receive emails before the authorization period for each order ends, then select Send a warning 1 day before an authorization expires. If you select this option but you don't use Shopify Payments, then you don't receive warning emails.
- Tap Save.

From the Shopify app, tap > Settings.

In the Store settings section, tap Payments.

In the Payment capture method section, select Manually.

Optional: If you use Shopify Payments and you want to receive emails before the authorization period for each order ends, then select Send a warning 1 day before an authorization expires. If you select this option but you don't use Shopify Payments, then you don't receive warning emails.

Tap Save.

- From the Shopify app, tap > Settings.
- In the Store settings section, tap Payments.
- In the Payment capture method section, select Manually.
- Optional: If you use Shopify Payments and you want to receive emails before the authorization period for each order ends, then select Send a warning 1 day before an authorization expires. If you select this option but you don't use Shopify Payments, then you don't receive warning emails.
- Tap ✓.

From the Shopify app, tap > Settings.

In the Store settings section, tap Payments.

In the Payment capture method section, select Manually.

Optional: If you use Shopify Payments and…


## PayPal Express Checkout

*Source: https://help.shopify.com/en/manual/payments/paypal*

### Troubleshooting common PayPal Express Checkout issues on Shopify

*Source: https://help.shopify.com/en/manual/payments/paypal/common-issues*

## Troubleshooting common PayPal Express Checkout issues on Shopify

When integrating PayPal with your Shopify store, several common errors can occur. Understanding these issues and their solutions can help ensure a smooth payment process for your customers.

### Unable to complete activation

To activate Paypal, your store's country must match the one specified in your PayPal account settings. You can update your store's country from the General settings page in your Shopify admin.

### Gateway error: Too many requests

If you receive an error indicating too many requests for operation, then it suggests that an excessive number of requests have been sent to PayPal within a short timeframe, potentially triggering a temporary suspension of your account for 24 hours. To resolve this, reach out to PayPal support for assistance.

### Invalid vendor account (PayFlow Pro)

Encountering an error related to an invalid vendor account during PayPal setup might indicate missing or incorrect credentials. Ensure that you generate the necessary Payflow credentials in your PayPal account and enter them correctly in the Payment providers page of your Shopify admin. The mandatory fields include Vendor/Merchant Login, Password, and Partner.

### Payment already processed for InvoiceID

This error typically occurs when the same PayPal account is linked to multiple Shopify stores, leading to duplication.



you want to receive emails before the authorization period for each order ends, then select Send a warning 1 day before an authorization expires. If you select this option but you don't use Shopify Payments, then you don't receive warning emails.

Tap✓.


# Payment Issues and Solutions

## Payment is pending

If you receive an error indicating payment is pending, it suggests that the payment was sent to an unverified PayPal account at the time of order creation. You need to verify your account email address, after which it could take up to two business days for the payment to be deposited. Before you mark the order as paid, you should confirm that you've received payment. Refer to the instructions provided on the PayPal help center for more information on how to confirm your email address.

## PayPal account type requirement

To use PayPal on your store, the PayPal account must be a professional business account. If you have a personal account, you can upgrade to a business account by following the instructions provided on the PayPal help center.

## Refund permission error

If you encounter an error stating you don't have permissions to make the API call, it could signify a connectivity issue between PayPal and Shopify. To address this, complete the following steps:

- Log in to your PayPal account to grant Shopify the required access.
- Deactivate and reactivate PayPal in your Payment providers settings to re-establish the connection.
- If required, orders received during the downtime might require manual refunds through your PayPal account until the connection is restored.

## PayPal Express Checkout customer experience

Source: https://help.shopify.com/en/manual/payments/paypal/customer-experience

PayPal Express Checkout is an accelerated checkout that keeps customers on your site while placing an order on your store, helping optimize your online checkout. PayPal Express Checkout allows customers to save their payment details.


# Understand how PayPal Express Checkout works

To pay for an order using PayPal Express Checkout, a customer goes through the following steps:

- When a customer visits your online store and adds items to their cart, they can opt to use PayPal Express Checkout.
- Customers proceed by logging into their PayPal accounts to review and confirm their purchases.
- After logging in, customers finalize their transactions securely.

**Note:** Buyer credit is available only for your customers with PayPal accounts based in the United States or the United Kingdom. There's no additional setup required to activate buyer credit for your customers.

### Address handling in PayPal Express Checkout

PayPal automatically fills the billing address fields with the customer's shipping address during checkout. Customers can edit this information by clicking Change.

Shopify sends only one address to PayPal, typically the shipping address. This setup is unchangeable because there's no way for Shopify to know ahead of time whether the customer has a PayPal account. As a result, Shopify can't send the billing address, such as when the customer is paying with a credit card instead.

When using PayPal Express Checkout as an accelerated checkout payment solution, your customers billing address might be missing when they select pickup in store.

**Tip:** Shopify Plus stores can work with a developer or Shopify Partner to make advanced customizations to their checkout.

### Activating guest payments

By default, PayPal Express Checkout prompts customers to log in or create a PayPal account. However, in certain regions, you can activate guest payments to allow customers to pay with their credit cards without a PayPal account. To activate this feature, link your credit card to your PayPal business account and then adjust the settings in your PayPal account accordingly. Learn more about setting up guest payments on 


# PayPal Express Checkout and Multiple Currencies

When using PayPal Express Checkout and relying on customer contact details, you might notice that the phone number field is missing from Shopify's order details page. If you choose to make the phone number a required field in PayPal, then you should ensure that the required fields in Shopify Checkout match those in PayPal to avoid connection errors.

While requesting a phone number can improve communication, it might also discourage some customers from completing their purchases. If the phone number isn't essential for your business operations, then you might want to consider making it an optional field to facilitate a seamless checkout process.

To require customer phone numbers through your PayPal account settings, you must have a PayPal business account. You can adjust this setting by logging into your PayPal account and configuring the phone number requirement accordingly.

### Steps:

- Log in to your PayPal account at paypal.com.
- Click the gear icon and select Account Settings.
- Click Website payments.
- Beside Website preferences, click Update.
- In Contact telephone number, choose an option for Contact telephone: 
  - On (Optional Field): Adds the phone number field without making it mandatory.
  - On (Required Field): Makes the phone number mandatory during checkout.
  - Off: Removes the phone number field entirely.

## PayPal multiple currencies

*Source: https://help.shopify.com/en/manual/payments/paypal/multicurrency*

When you sell in multiple currencies through Shopify Payments, you can accept payments in various currencies using PayPal. This feature allows customers to pay for their orders using their preferred currency, with both PayPal and Shopify Checkouts displaying the transaction in the customer's selected currency. Refunds a

# Understanding multi-currency order processing

By default, for each multi-currency order paid through PayPal, you need to review and accept the payment manually before marking the order as paid and ready to ship. Payment receipts from PayPal provide detailed information on exchange rates and associated fees.

If you decide to decline an order, then the customer can't checkout and they receive an error stating that you don't accept their currency. In your PayPal settings, you can select accept all orders automatically to avoid having to review each order manually.

If your PayPal settings are configured to automatically decline all multi-currency orders, then customers attempting to make purchases in unsupported currencies will receive an error message. However, you aren't be notified of these failed transactions.

## Configuring multi-currency settings in PayPal

In your PayPal settings, you can choose from the following options to customize how multi-currency orders are handled:

- Accept all orders automatically
- Review and accept or decline each order manually
- Decline all multi-currency orders

For more information about changing your settings in PayPal, refer to How to accept foreign payments with your PayPal Business accounts.

## PayPal Express Checkout for India

*Source: https://help.shopify.com/en/manual/payments/paypal/paypal-india*

In India, you can add PayPal Express Checkout as an option in the payment method step during the checkout process. The PayPal integration supports purchases made in United States Dollars (USD).

##### Note

Merchants using PayPal Express Checkout can't receive domestic INR payments from other PayPal users.

### Set up your account

To use the PayPal Express Checkout, you need to sign up for a new account with PayPal. If you don't have a PayPal account, you need to create one.


# PayPal Integration

When you set up a new PayPal account you need to verify your business information, and complete the Know Your Customer (KYC) procedure. If you have any questions about creating your account, then contact PayPal Customer Support.

If you want to issue refunds or manually capture payments using PayPal, then you need to give Shopify permissions from your PayPal account.

For security, only the store owner can edit your store's PayPal Express information.

If you've used another PayPal account recently, then the email for that account might already be filled in. Make sure you're using the email for the account you want to connect to your store.

## Steps:

- From your Shopify admin, go to Settings > Payments.
- In the PayPal section, select your PayPal account type.
- Click Activate.
- Enter the email address for your PayPal account, then click Next.
- Enter the password for your PayPal account, then click Log In.
- On the PayPal permissions page, click I Give Permission.
- On the PayPal confirmation page, click Go back to Shopify.
- Make a test transaction to make sure everything is set up properly.

From your Shopify admin, go to Settings > Payments.

In the PayPal section, select your PayPal account type.

Click Activate.

Enter the email address for your PayPal account, then click Next.

Enter the password for your PayPal account, then click Log In.

On the PayPal permissions page, click I Give Permission.

On the PayPal confirmation page, click Go back to Shopify.

Make a test transaction to make sure everything is set up properly.

## PayPal Seller Protection

*Source: https://help.shopify.com/en/manual/payments/paypal/paypal-seller-protection*

If your customers use PayPal as a payment method, then you might be eligible for PayPal Seller Protection. If your customers place their order using PayPal wallet with Sho


# PayPal Seller Protection

Seller Protection protects you from chargebacks, reversals, and certain claims for the full amount on eligible payments. Protection is available for two types of customer complaints:

- Unauthorized transaction: A transaction that the account holder claims they didn't authorize. This includes both internal claims made through PayPal and external chargebacks made through the card issuer.
- Item Not Received (INR): A claim made through PayPal that the customer paid for an item but didn't receive it. Seller Protection does not cover chargebacks for Item Not Received.

Orders purchased through PayPal will have one of the following Seller Protection ratings:

- Eligible: the order is protected by PayPal's Seller Protection for unauthorized payments and items not received.
- Ineligible: the order isn't protected by Seller Protection.

**Note**

PayPal Seller Protection isn't managed by Shopify. If you're having issues with a PayPal transaction, then you should contact PayPal. Shopify can't manage or access your PayPal account.

## Eligibility criteria

To be eligible for Seller Protection you need to meet the requirements for the respective eligibility category.

If you edit an order after it's been deemed Eligible for PayPal Seller Protection, then the order is evaluated again. In some cases, the changes that you make can cause an order's eligibility rating to change.

### Unauthorized transaction category

- The item must be a physical good that can be shipped, or a virtual good that meets intangible goods additional requirements.
- The item must be shipped to the same address that's listed on the transaction and order pages under Shipping address.
- You must respond to Paypal's request for documentation or other information promptly.
- The payment must be rated as Eligible on the transaction page for chargebacks.
- You must provide proof.


# Understanding Reference Transactions for automatic billing with PayPal Express Checkout

## Item not received category

- The item must be a physical good that can be shipped, or a virtual good that meets intangible goods additional requirements.
- The item must be shipped to the same address that's listed on the transaction and order pages under Shipping address.
- You must respond to Paypal's request for documentation or other information promptly.
- The payment must be rated as Eligible on the transaction page for chargebacks.
- You must provide proof of delivery. Signature confirmation is required for orders of $750 USD or more.

### Note

PayPal Seller Protection for the 'Item Not Received' category applies to claims made within PayPal's Resolution Center. It does not extend to 'Item Not Received' chargebacks filed with an external card issuer.

### Note

PayPal recommends shipping an item within seven days of payment receipt. If the payment is for a pre-ordered item, then you need to ship within the time frame that you specified in the item listing.

## Items not covered by PayPal Seller Protection

To learn which items and transactions aren't covered, refer to PayPal's list of items and transactions that aren't covered by Seller Protection.

### Caution

If you're having issues with a PayPal transaction, then you can contact PayPal. Shopify can't manage or access your PayPal account. Make sure to review PayPal's location-specific User Agreement before you contact PayPal. If the order was placed using PayPal Wallet on Shopify Payments in France, or PayPal Wallet for Shopify Payments in the United States, then you can contact Shopify Support.

*Source: https://help.shopify.com/en/manual/payments/paypal/reference-transactions*

## Understanding Reference Transactions for automatic billing with PayPal Express Checkout

In certain scenarios, apps might require automatic customer charges, such as for subscriptions or post-purchase offers.


## Obtaining reference transactions approval

When PayPal Express is active on your store, Shopify automatically requests Reference Transactions approval from PayPal on your behalf. This request is triggered when Shopify detects the use of an app that charges customers automatically. If you haven't yet been approved for Reference Transactions with PayPal and a customer places an order involving a subscription, then Shopify hides PayPal as a payment option during checkout. However, if you're using a post-purchase upsell app, then PayPal still displays as a payment option during checkout, even without Reference Transactions approval. At the same time, any post-purchase offers generated by the upsell app don't display to the customer. If you haven’t received approval from PayPal, then you might want to contact PayPal support.

## Checking approval status

Before Shopify can request approval for Reference Transactions from PayPal, you must complete the setup of your PayPal account. After the request is submitted on your behalf, you can verify your approval status for Reference Transactions by checking the status of your request on the Payments page of your Shopify admin.

PayPal communicates the approval status for Reference Transactions by email. In some cases, PayPal might reach out for additional information before granting approval. After you're approved, Shopify displays PayPal Express as a payment option on your store for orders involving automatic billing.

## Handling denials and seeking assistance

If your PayPal account is denied approval for Reference Transactions, then PayPal might not notify you directly. To confirm the status of your request, you can check the Payments page of your Shopify admin.


## Set up PayPal Express Checkout on your store

When you create your Shopify store, a PayPal Express Checkout account is automatically generated using the email address that you use to sign in. This account allows you to receive payments from PayPal orders. If you already have a PayPal account associated with the email that you use for your store, then you can start receiving payments immediately. However, for full functionality, including issuing refunds and capturing payments manually, you need to complete the setup of your PayPal account. If you choose not to use PayPal, then you can deactivate it in your Shopify admin.

If you don't have a PayPal professional business account linked to the email that you use for your store, then you can either add your email to an existing PayPal account or sign up for a new PayPal business account using the same email address you use to sign into your store.

For security, only the store owner can edit your store's PayPal Express information.

If you need help setting up PayPal Express Checkout, you can hire a Shopify Partner. 

If you've used another PayPal account recently, then the email for that account might already be filled in. Make sure you're using the email for the account that you want to connect to your store. To find your PayPal account email address, go to Settings > General, and then find your Store email in the Store details section.

If you receive an error indicating payment is pending, it suggests that the payment was sent to an unverified PayPal account at the time of order creation. You need to verify your account email address, after which it could t


## PayPal Setup Instructions

It may take up to two business days for the payment to be deposited. Before you mark the order as paid, you should confirm that you've received payment. Refer to the instructions provided on the PayPal help center for more information on how to confirm your email address.

##### Caution

PayPal Standard isn't an available payment method integration.

##### Steps:

- From your Shopify admin, go to Settings > Payments.
- In the Additional payment methods section, click Setup incomplete next to PayPal.
- Click Complete setup.
- Enter the email address for your PayPal account, and then click Next.
- Enter the password for your PayPal account, and then click Next.
- On the Tell us about your business page, enter your business details.
- Review and select the policy and permissions statements, and then click Agree and Create Account.
- On the Describe your business page, do the following:
  - Select your business type from the drop-down menu.
  - Enter your business details.
  - Click Next.
- On the Tell us more about you page, enter your details, and then click Submit.
- On the confirmation page, click Go back to Shopify.
- Make a test transaction to confirm that everything is set up properly.

From your Shopify admin, go to Settings > Payments.

In the Additional payment methods section, click Setup incomplete next to PayPal.

Click Complete setup.

Enter the email address for your PayPal account, and then click Next.

Enter the password for your PayPal account, and then click Next.

On the Tell us about your business page, enter your business details.

Review and select the policy and permissions statements, and then click Agree and Create Account.

On the Describe your business page, do the following:

Select your business type from the drop-down menu.

Enter your business details.

Click Next.

On the Tell us more about you page, enter your details, and then click Submit.

On the confirmation page, click Go back to Shopify.

Make a test transaction to confirm that everything is set up properly.


```markdown
## Setting up PayPal in Shopify

- From the Shopify app, tap Settings.
- In the Store settings section, tap Payments.
- In the Additional payment methods section, tap Setup incomplete next to PayPal.
- Tap Complete setup.
- Enter the email address for your PayPal account, and then tap Next.
- Enter the password for your PayPal account, and then tap Next.
- On the Tell us about your business page, enter your business details.
- Review and select the policy and permissions statements, and then tap Agree and Create Account.
- On the Describe your business page, do the following:
- Select your business type from the drop-down menu.
- Enter your business details.
- Tap Next.
- On the Tell us more about you page, enter your details, and then tap Submit.
- On the confirmation page, tap Go back to Shopify.
- Make a test transaction to confirm that everything is set up properly.

- From the Shopify app, tap Settings.
- In the Store settings section, tap Payments.
- In the Additional payment methods section, tap Setup incomplete next to PayPal.
- Tap Complete setup.
- Enter the email address for your PayPal account, and then tap Next.
- Enter the password for your PayPal account, and then tap Next.
- On the Tell us about your business page, enter your business details.
- Review and select the policy and permissions statements, and then tap Agree and Create Account.
- On the Describe your business page, do the following:
- Select your business type from the drop-down menu.
- Enter your business details.
- Tap Next.
- On the Tell us more about you page, enter your details, and then tap Submit.
- On the confirmation page, tap Go back to Shopify.
- Make a test transaction to confirm that everything is set up properly.
```

# Setting up PayPal Express Checkout

- Review and select the policy and permissions statements, and then tap Agree and Create Account.
- On the Describe your business page, do the following:
- Select your business type from the drop-down menu.
- Enter your business details.
- Tap Next.
- On the Tell us more about you page, enter your details, and then tap Submit.
- On the confirmation page, tap Go back to Shopify.
- Make a test transaction to confirm that everything is set up properly.

From the Shopify app, tap > Settings.

In the Store settings section, tap Payments.

In the Additional payment methods section, tap Setup incomplete next to PayPal.

Tap Complete setup.

Enter the email address for your PayPal account, and then tap Next.

Enter the password for your PayPal account, and then tap Next.

On the Tell us about your business page, enter your business details.

Review and select the policy and permissions statements, and then tap Agree and Create Account.

On the Describe your business page, do the following:

Select your business type from the drop-down menu.

Enter your business details.

Tap Next.

On the Tell us more about you page, enter your details, and then tap Submit.

On the confirmation page, tap Go back to Shopify.

Make a test transaction to confirm that everything is set up properly.

## Checkout language configuration

Shopify shares with PayPal Express Checkout which language to use during checkout based on your store's checkout language settings. If your checkout language is set to English, then Shopify attempts to detect the customer's location to inform PayPal about the preferred language for display.

Shopify considers the customer's shipping address and their location based on the IP address to set the language preference. In cases where customer details are unavailable before checkout, PayPal uses your store address from the Settings > General page under Store details to determine the language displayed during checkout.

## Address handling in PayPal Express Checkout

PayPal Expre





## Checkout automatically fills the billing address fields with the customer's shipping address during checkout. Customers can edit this information by clicking Change.

Shopify sends only one address to PayPal, typically the shipping address. This setup is unchangeable because there's no way for Shopify to know ahead of time whether the customer has a PayPal account. As a result, Shopify can't send the billing address, such as when the customer is paying with a credit card instead.

When using PayPal Express Checkout as an accelerated checkout payment solution, your customers billing address might be missing when they select pickup in store.

**Tip**

Shopify Plus stores can work with a developer or Shopify Partner to make advanced customizations to their checkout.

### Testing PayPal Express Checkout integration

If your store is on a trial plan, then you need select a paid plan to activate your checkout and make a test transaction. The trial end date remains unchanged.

To test credit card processing, create a test product and make a purchase from your store using a different PayPal account than the one designated to receive payments on your store.

### Deactivate PayPal Express Checkout

If you don't want to use PayPal Express Checkout, then you can deactivate it in your Shopify admin. Your account details will be saved and you can reactivate PayPal Express Checkout at any time.

**Steps:**

- From your Shopify admin, go to Settings > Payments.
- In the Additional payment methods section, click PayPal.
- Click Deactivate.

From your Shopify admin, go to Settings > Payments.

In the Additional payment methods section, click PayPal.

Click Deactivate.

- From the Shopify app, tap > Settings.
- In the Store settings section, tap Payments.
- In the Additional payment methods section, tap PayPal.
- Tap Deactivate.

From the Shopify app, tap > Settings.

In the Store settings section, tap Payments.

In the Additional payment methods section, tap PayPal.

Tap Deactivate.

- From the Shopify app


## Shop Cash

Shop Cash is a rewards program available to Shop app customers with billing addresses and verified phone numbers in the United States and Canada. Shop Cash can be earned and redeemed only through stores in the United States and Canada, when a purchase is made in the Shop app or on the Shop website.

You can't opt out of accepting Shop Cash as a payment method.

Your customers can learn more about Shop Cash by visiting the Shop Help Center.

### Note

As of March 31, 2025, some customer notification templates have been updated to display Shop Campaigns offers and Shop Cash in the transaction record. Learn which notification templates are impacted, and how to edit your customer notification templates to display Shop Campaigns offers and Shop Cash in the transaction record.

### Get paid with Shop Cash

When a customer uses Shop Cash towards an order, their Shop Cash is applied first, and any remaining balance is paid for with Shop Pay.

You get paid for orders made using Shop Cash as a payment method the same way that you're paid for Shop Pay orders. When you view a payout that includes Shop Cash, the payment type displays on the statement as Shop Cash Credit. Shopify funds Shop Cash, and there's no additional cost to you to accept Shop Cash beyond the Shopify Payments payout fees that are deducted from your payout.

Payouts for purchases made with Shop Cash are processed four times daily at 12:00 am, 6:00 am, 12:00 pm, and 6:00 pm ET. Depending on how many Shop Cash orders were placed since the last processing time, each Shop Cash Credit payout transaction may cover one or multiple orders. You can view your payout tr


# Shop Cash and Shop Pay

Shop Cash also appears as a payment method in your Shopify analytics, as part of your finance reports.

##### Note

Some third-party integrations, such as enterprise resource planning systems (ERPs), order management systems, fulfillment systems, or apps, might not recognize Shop Cash as a payment method. If your store uses an integration that doesn't recognize Shop Cash, then you can map shop_cash as a new payment method. Contact the provider of your third-party app or system for help.

## Refund an order paid for with Shop Cash

When you fully refund an order that was made using Shop Cash, the refund is first applied to the card that your customer used with Shop Pay. Any remaining balance is then credited back to the customer in Shop Cash. Customers can check their Shop Cash balance in the Shop app.

For example, if a customer pays for a $100 order with $20 Shop cash, and $80 through Shop Pay, then they're refunded up to $80 to their Shop Pay payment method. The rest of the refund is credited back to their Shop Cash balance.

If you partially refund an order that includes Shop Cash as a payment type, then you can choose the refund amount that's refunded to the Shop Pay payment method, and how much is credited back to the customer's Shop Cash balance.

Learn how to refund an order made with Shop Pay.

## Shop Pay accelerated checkout for fast, secure payments

Source: https://help.shopify.com/en/manual/payments/shop-pay

### Customer accounts

Source: https://help.shopify.com/en/manual/customers/customer-accounts/new-customer-accounts

### Shop

Source: https://help.shopify.com/en/manual/online-sales-channels/shop

### Requirements for displaying your store in Shop

Source: https://help.shopify.com/en/manual/online-sales-channels/shop/elig

```markdown
# Requirements for displaying your store in Shop

To have your store displayed in Shop, there are certain requirements that your store must meet. These requirements ensure a consistent experience for merchants and customers. It's important to review and fulfill the following main criteria:

- Your store complies with Shopify's Terms of Service and Acceptable Use Policy.
- Your store is on an active Starter plan or higher. 
- Your store has Shopify Payments activated. 
- Your store has Shop Pay activated.
- Your store has had a chargeback rate of less than 1% in the last six months. Your chargeback rate includes any chargebacks placed on transactions that are processed with Shopify Payments.
- Eligible merchants are automatically added to become searchable within the Shop app. You don't need to have the Shop channel installed to be eligible, though installing it gives you access to additional features and settings. Orders can still come through the Shop app even if the sales channel isn't installed.
- At least one of your products meets Shop's product eligibility requirements. If you sell a combination of prohibited products and approved products, then only approved products display in Shop. 
- Your store has the Online Store sales channel, and the store isn't password protected.
- You're not using any password control or age verification apps such as Advanced Registration, B2B Login Access Management, Login to View Price, and M
```

## Shop sign-in features

Shop Pay and Shop sign-in features are offered by Shopify as a direct service to customers to streamline their shopping experience on Shopify stores. After you activate Shop Pay on your online store, Shopify collects associated data directly from Shop account users who choose to use these features. This includes data collected as they browse your storefront after signing-in with Shop, consistent with Shopify's Privacy Policy.

Sign in with Shop on customer accounts is available on stores that use customer accounts or legacy customer accounts.

Sign in with Shop activation depends on whether you use Shop Pay and your customer account type:

- Sign in with Shop is activated automatically on stores using customer accounts with Shop Pay activated.
- Stores using customer accounts without Shop Pay activated can turn Sign in with Shop on or off. The following default settings apply depending on your store's plan: Sign in with Shop is turned on by default for stores on the Shopify, Shopify Advanced, and Retail plans. Sign in with Shop is turned off by default for stores on the Shopify Plus plan.
- Stores using legacy customer accounts can activate Sign in with Shop only when Shop Pay is also activated.

Customers signed in with Shop can check out in one tap with their saved shipping and billing information automatically pre-filled with Shop Pay, and activate syncing features across their Shopify experience.





# Activating Shop Pay

To activate Shop Pay on your Shopify store, follow the steps based on your device. After you've completed these steps, your customers can use Shop Pay to check out on your store. If you want to customize the language of your Shop Pay checkout, then you can refer to the article on updating Shop Pay checkout default wording.

Activating Shop Pay also adds the following Shop features to your store when eligible:

- Sell with Shop is automatically activated on stores using Shop Pay that meet all Shop channel eligibility requirements. This feature displays your eligible products in the Shop app for customers to discover and purchase.
- Sign in with Shop is automatically activated on stores using Shop Pay and customer accounts. This feature lets customers sign in to your online store using their Shop account for a more personalized experience.

## Shop sign-in features

Customers are also signed in to the online store automatically after they've completed checkout on your store using Shop Pay. Learn more about the Shop customer experience.

You can also add the following Shop sign-in features to your store to offer your customers a more personalized shopping experience:

- Add a Sign in with Shop button to any page on your store to prompt your customers to sign into your storefront using their Shop credentials.
- Add a Follow on Shop button to let customers follow your store in the Shop app. Followers receive store updates through push notifications, in-app messages, and feed recommendations.
- Lead capture with Shop integrates with your existing lead capture forms to remove the friction of searching, copying, and pasting discount codes for your customer. After Shop customers sign in, their discount code automatically applies at checkout.

##### Grow your business

Want to learn more about how Shop sign-in features can benefit your store? Refer to How to Boost Conversions With Shop's Sign-in Features.

*Source: https://help.shopify.com/en/manual/payments/shop-pay/activating-shop-pay*


## Receive payouts for payments made through Shop Pay

It's important to complete the setup for Shop Pay, including your business details and banking information, to receive payouts. If you don't complete the setup within 21 days of receiving your first payment through Shop Pay, then all payments will be automatically refunded to the customer. Learn more about getting paid with Shop Pay.

## Activate Shop Pay

- From your Shopify admin, go to Settings > Payments.
- In the Shopify Payments section, click Manage.
- In the Shop Pay section, check Shop Pay.
- Click Save.

From your Shopify admin, go to Settings > Payments.

In the Shopify Payments section, click Manage.

In the Shop Pay section, check Shop Pay.

Click Save.

- From the Shopify app, tap > Settings.
- In the Store settings section, tap Payments.
- In the Shopify Payments section, click Manage.
- In the Shop Pay section, check Shop Pay.
- Click Save.

From the Shopify app, tap > Settings.

In the Store settings section, tap Payments.

In the Shopify Payments section, click Manage.

In the Shop Pay section, check Shop Pay.

Click Save.

- From the Shopify app, tap > Settings.
- In the Store settings section, tap Payments.
- In the Shopify Payments section, click Manage.
- In the Shop Pay section, check Shop Pay.
- Click Save.

From the Shopify app, tap > Settings.

In the Store settings section, tap Payments.

In the Shopify Payments section, click Manage.

In the Shop Pay section, check Shop Pay.

Click Save.

## Shop Pay for third-party gateways

Shop Pay can also be activated as an accelerated checkout for third-party gateways, allowing customers to use Shop Pay on your online store, Facebook, and Instagram.

### Shop Pay for third-party gateways eligibility requirements

To activate Shop Pay for third-party gateways.


## Requirements for Using Shop Pay with Third-Party Gateways

Your store needs to meet the following requirements:

- Your online store is located in Australia, France, or the United States.
- Your online store meets the Shopify Payments requirements for your location:
  - Requirements for Shopify Payments in Australia
  - Requirements for Shopify Payments in France
  - Requirements for Shopify Payments in the United States
- To use the Global-e third-party payment gateway with Shop Pay, you need to contact Global-e, and then activate Shop Pay for Global-e payment gateway in your Shopify admin.

### Activate Shop Pay for Third-Party Gateways

- From your Shopify admin, go to Settings > Payments.
- In the Third-party payment providers section, click Manage.
- In the Shop Pay section, check Enable Shop Pay.
- Click Save.
- In the Shop Pay section, click Complete set up.
- Enter the required details about your online store and banking information, and then click Save.

From your Shopify admin, go to Settings > Payments.

In the Third-party payment providers section, click Manage.

In the Shop Pay section, check Enable Shop Pay.

Click Save.

In the Shop Pay section, click Complete set up.

Enter the required details about your online store and banking information, and then click Save.

- From the Shopify app, tap > Settings.
- In the Store settings section, tap Payments.
- In the Third-party payment providers section, click Manage.
- In the Shop Pay section, check Enable Shop Pay.
- Click Save.
- In the Shop Pay section, click Complete set up.
- Enter the required details about your online store and banking information, and then click Save.

From the Shopify app, tap > Settings.

In the Store settings section, tap Payments.

In the Third-party payment providers section, click Manage.

In the Shop Pay section, check Enable Shop Pay.

Click Save.

In the Shop Pay section, click Complete set up.

Enter the required details about your online store and banking information, and then click Save.

- From the Shopify app, tap > Settings.
- In the Store settings section, tap Payments.
- In the Third-party payment provider


## Setting up Shop Pay

- In the Shop Pay section, check Enable Shop Pay.
- Click Save.
- In the Shop Pay section, click Complete set up.
- Enter the required details about your online store and banking information, and then click Save.

From the Shopify app, tap > Settings.

In the Store settings section, tap Payments.

In the Third-party payment providers section, click Manage.

In the Shop Pay section, check Enable Shop Pay.

Click Save.

In the Shop Pay section, click Complete set up.

Enter the required details about your online store and banking information, and then click Save.

## Guidelines for using the Shop Pay logo

*Source: https://help.shopify.com/en/manual/payments/shop-pay/assets*

When you use Shop Pay logos, you agree to Shop Pay Trademark Usage Guidelines, and understand that violating these guidelines will result in the termination of your license, or permission to use Shop Pay brand assets. Make sure that you follow the Shopify guidelines for using the Shop Pay logos correctly.

You can download all Shop Pay logos as a zip file that includes .eps, .jpg, .png, and .svg. Whenever possible, display the Shop Pay logo in full color.

Download all Shop Pay logos

For guidance on using Shop Pay Installments brand artwork, refer to using Shop Pay Installments artwork.

For guidance on using the Shopify brand, including The Shopping Bag and the italicized Shopify wordmark, refer to using our brand.

### Shop Pay primary logo

Whenever possible, display the Shop Pay primary logo in full color. The Shop Pay logo is also available in monotone colors.

Download Shop Pay primary logo

### Monotone logos

When you can't use the full color logo, use the monotone option that provides the most contrast.

Use the monotone logo in the following circumstances:

- when you require single color printing
- when you can't get accurate color representation
- when you use a background with low contrast
- when you use a busy or patterned background


# Shop Pay Logo Usage Guidelines

### Clear Space Around the Shop Pay Logo

When you use Shop Pay logos, always keep a clear space or padding of 'X' around the logo to maximize its visual impact in every composition. 'X' refers to the height of the logo.

### Minimum Size of the Shop Pay Logo

To maintain the visual integrity of the Shop Pay logo, don't scale it below 105 x 25 pixels (px).

### Best Practices

When you use the Shop Pay logo in your online store, consider the recommendations. 

Here are some examples of what you should avoid when using the Shop Pay logo.

Learn more about designing for web accessibility.

### Add Payment Buttons

If you're using Shop Pay, then you can use the Shop Pay checkout button or the Buy with Shop Pay button.

##### Note

Shop Pay buttons can't be edited.

#### Shop Pay Checkout Button

The Shop Pay checkout button is located in dedicated express checkout sections. The button is often used when it's bundled with other express payment options on cart pages or on checkout.

#### Buy with Shop Pay Button

The Buy with Shop Pay button is used when it’s isolated and lacks further context on the page. The inclusion of the words Buy with lets your customers know what happens when they click the button. This button is often used on product pages where it creates a cart and sends the customer directly to Shop Pay.

### Trademark Usage Guidelines

These guidelines explain how you must use and visually present the Shop Pay brand assets. Use of the Shop Pay brand assets indicates your acceptance of these guidelines and that you understand that your use of these brand assets in violation of these guidelines will result in automatic termination of your license and/or permission to use them.

- You may only use these brand assets following the guidelines set out on this page and only for the purpose of promoting the store of a Shopify merchant that has activated Shop Pay, unless oth


## Deactivating Shop Pay

To deactivate Shop Pay on your Shopify store, follow the steps based on your device. After you deactivate Shop Pay, your customers won't have the option to use Shop Pay as a checkout method. To reactivate Shop Pay in the future, you can follow the steps to activate Shop Pay.

### Considerations for deactivating Shop Pay

Remember, Shop Pay provides a seamless and convenient checkout experience for your customers. Before deactivating Shop Pay, consider the impact of deactivating it on your store's conversion rates and customer satisfaction.

#### Impact on subscriptions

Subscriptions that were created when Shop Pay was active are designed to use Shop Pay for the entire duration of the subscription. If you deactivate Shop Pay, then subscription payments will fail because Shop Pay is no longer activated. After multiple failed bill

## Deactivating Shop Pay and Managing Subscriptions

When you deactivate Shop Pay, subscription payments will fail because Shop Pay is no longer activated. After multiple failed billing attempts, the subscriptions are cancelled. This applies to all subscription apps that use Shop Pay as a payment method.

Before deactivating Shop Pay it's crucial to handle existing subscriptions to avoid disruption to your subscribers.

- Review all active subscriptions in your subscription management dashboard.
- Contact your subscribers to inform them about the upcoming change.
- Work with your subscription app provider to manage the transition.

## Deactivate Shop Pay

- From your Shopify admin, go to Settings > Payments.
- In the Shopify Payments section, click Manage.
- Click Manage payment methods.
- In the Shop section, deactivate the Shop Pay option.
- On the Deactivate Shop Pay dialog, click Deactivate.

- From the Shopify app, tap > Settings.
- In the Store settings section, tap Payments.
- In the Shopify Payments section, click Manage.
- Tap ⋮, and then select Manage payment methods.
- In the Shop section, deactivate the Shop Pay option.
- On the Deactivate Shop Pay dialog, click Deactivate.


## Shop Pay Installments

*Source: https://help.shopify.com/en/manual/payments/shop-pay-installments*

### Activating Shop Pay Installments

*Source: https://help.shopify.com/en/manual/payments/shop-pay-installments/activating-shop-pay-installments*

##### Note

Shop Pay Installments is available to eligible stores in the United States, Canada, and the United Kingdom.

Shop Pay Installments is available only to the following stores that meet Shop Pay Installment's eligibility requirements and have both Shopify Payments and Shop Pay activated:

- Stores in the United States that sell in USD
- Stores in Canada that sell in CAD
- Stores in the United Kingdom that sell in GBP

If you're eligible to use Shop Pay Installments, then you can activate it.

Your customers must also meet certain eligibility requirements.

##### Note

Premium installments options, including 0% monthly financing and longer terms, are now available to eligible merchants. To check if your store is eligible, follow the steps to activate Shop Pay Installments.

### Activate Shop Pay Installments

- From your Shopify admin, go to Settings > Payments.
- In the Shopify Payments section, click Manage.
- In the Shop Pay section, check Shop Pay Installments, and then click Save.
- Optional: To check your eligibility


# Shop Pay Installments

To manage premium installment options, click **Manage** under Shop Pay Installments. If eligible, click **Select premium package** to accept the offered financing options.

From your Shopify admin, go to **Settings** > **Payments**.

In the **Shopify Payments** section, click **Manage**.

In the **Shop Pay** section, check **Shop Pay Installments**, and then click **Save**.

Optional: To check your eligibility for Premium installments options, click **Manage** under Shop Pay Installments.

## Shop Pay Installments for Shopify POS

If you use Shopify POS to sell products in person, you can offer Shop Pay Installments to customers in store. Learn how to activate Shop Pay Installments for Shopify POS.

**Note:** Shop Pay Installments for retail locations is available only to stores in the United States. If your store isn't in the United States, you can’t activate Shop Pay Installments for retail locations, and you shouldn’t promote it for in-store purchases.

## Order export CSV structure for Shop Pay Installments

When you export a comma-separated values (CSV) spreadsheet of your orders from the Orders page of your Shopify admin, the **Payment Method** field displays **Shopify Payments** instead of **Shop Pay Installments** to describe the payment method. Learn more about exporting orders to a CSV file.

## Shop Pay Installments cart page banner

*Source: https://help.shopify.com/en/manual/payments/shop-pay-installments/cart-banner*

The Shop Pay Installments cart banner is displayed below the subtotal on the cart page. This banner informs customers they can pay in installments.

After activating Shop Pay Installments, you'll need to add the cart page banner.

### Add the cart page banner

If you're comfortable reading and editing theme code, you can identify where to make changes and update the cart form.

#### Identify where to make changes

The code for t


## Cart Banner Placement

The cart banner needs to be included inside every page where the cart is displayed, preferably close to the subtotal. Depending on your theme, the cart subtotal can be found in various locations. Common locations include:

- cart-template.liquid
- main-cart-footer.liquid
- cart.liquid

**Tip:** If you're not comfortable reading and editing theme code, you can have your theme updated for free by submitting a request to HeyCarson. HeyCarson is a Shopify Partner agency that's partnered with Shopify to help you update your theme with the Shop Pay Installments cart page and product page banners.

#### Update the cart form

**Tip:** Before making any changes, duplicate your theme and make changes in the duplicate so that you can more easily revert any changes that you make.

**Steps:**

- From your Shopify admin, go to Online Store > Themes.
- Find the theme you want to edit, click the … button to open the actions menu, and then click Edit code.
- Open the relevant file.
- Find the line that contains the cart subtotal.
- Create a new line directly below and paste the following on that line:

From your Shopify admin, go to Online Store > Themes.

Find the theme you want to edit, click the … button to open the actions menu, and then click Edit code.

Open the relevant file.

Find the line that contains the cart subtotal.

Create a new line directly below and paste the following on that line:

```
{% form 'cart', cart %}
{{ form | payment_terms }}
{% endform %}
```

- Click Save.

- From the Shopify app, tap.
- In the Sales channels section, tap Online Store.
- Tap Manage themes.
- Find the theme you want to edit, click the … button to open the actions menu, and then click Edit code.
- Open the relevant file.
- Find the line that contains the cart subtotal.
- Create a new line directly below and paste the following on that line:


## Shop Pay Installments customer experience

Shop Pay Installments is available to eligible stores in the United States, Canada, and the United Kingdom.

Use this page to learn about your customers' online checkout experience with Shop Pay Installments, how to refund an order that was made using Shop Pay Installments, and the Shop Pay Installments Purchasing Power early access feature.

### Eligibility requirements for customers

To pay for an order using Shop Pay Installments, customers must meet certain eligibility requirements. For example, the customer must have a billing address in the United States, Canada, or the United Kingdom, and be signed up for Shop Pay. The total order amount that the customer is paying for must be between the following amounts depending on their location:

- $35 to $30,000 USD in the United States
- $35 to $30,000 CAD in Canada
- £50 to £30,000 GBP in the United Kingdom

To learn more details about customer eligibility for Shop Pay Installments, refer to Shop Pay Installments eligibility and requirements on the Shop Help Center.

### Available installments payment options

Your customers can choose between the following installment payment options at checkout, depending on their location and their order amount.

#### Installments payment options in the United States

Customers 





## Payment Options by Country

Customers in the United States can choose from the following payment options at checkout, depending on their order amount:

- Two biweekly, interest-free payments, for orders from $35 to $50 USD.
- Four biweekly, interest-free payments, for orders from $50 to $999.99 USD.
- Monthly payments for orders from $150 to $30,000 USD. Monthly installment orders are interest-bearing from 0 to 36% APR where available and subject to federal, state, and provincial regulatory limitations. Orders paid for in monthly installments can be paid in 3, 6, 12, 18, or 24 months depending on the purchase amount. If an order exceeds $20,000 USD, then the customer pays a down payment for the remaining balance upfront. For example, if the order total is $25,000 USD, then the customer pays $5,000 USD upfront, and the remaining $20,000 USD is split into equal, interest-bearing, monthly payments.

### Installments payment options in Canada

Customers in Canada can choose from the following payment options at checkout, depending on their order amount:

- Two biweekly, interest-free payments, for orders from $35 to $50 CAD.
- Four biweekly, interest-free payments, for orders from $50 to $999.99 CAD.
- Monthly payments for orders from $150 to $30,000 CAD. Monthly installment orders are interest-bearing from 0 to 31.99% APR where available and subject to provincial regulatory limitations. Orders paid for in monthly installments can be paid in 3, 6, 12, 18, or 24 months depending on the purchase amount. A down payment may be required. If an order exceeds $20,000 CAD, then the customer pays a down payment for the remaining balance upfront. For example, if the order total is $25,000 CAD, then the customer pays $5,000 CAD upfront, and the remaining $20,000 CAD is split into equal, interest-bearing, monthly payments.

### Installments payment options in the United Kingdom

Customers in the United Kingdom can choose from the following payment options at checkout, depending on their order amount:

- Three intere


## Shop Pay Installments

st-free payments for orders from £50 to £999.99 with the initial payment due at checkout.
- Monthly interest-bearing payments for orders from £150 to £30,000. APR ranges up to 35.99% APR with a 22% Representative APR. Orders paid for in monthly installments can be paid in 3, 6, 12, 18 and 24 months depending on the purchase amount. A down payment may be required.
- If an order exceeds £17,500, the customer pays a down payment for the remaining balance upfront. For example, if the order total is £20,000, then the customer pays £2,500 upfront, and the remaining £17,500 is split into equal, interest-bearing, monthly payments.

### Online checkout experience for customers using Shop Pay Installments

When a customer views your products, the following information about Shop Pay Installments displays:

- Calculated installment payment amounts.
- Detailed information for customers who want to learn more about Shop Pay Installments.
- The latest compliance and regulatory information.

To pay for an order using Shop Pay Installments, a customer goes through the following steps:

- The customer adds items to their cart.
- The customer checks out using Shop Pay.
- The customer selects to pay in installments.
- The customer reviews all of the installment payment options that are available to them, and then chooses an option.
- The customer reviews their purchase, and then makes their first payment at checkout.

The remaining payments are automatically charged to the customer's card based on the payment schedule they choose. Customers get an email reminder before each payment is charged.

After the order is completed, you receive full payment for the order upfront, excluding the fee incurred for using Shop Pay Installments.

### Refunding an order made using Shop Pay Installments

When you refund an order that was made using Shop Pay Installments, you send the payment back to the customer. If a customer requests a refund for an order they've made monthly payments for, then they…


## Shop Pay Installments eligibility requirements

If you issue a refund in the form of store credit or a gift card, this has no impact on the customer's payment schedule or balance with Affirm. The customer is still required to make all remaining payments to Affirm according to their original payment schedule. For this reason, it's recommended to process refunds back to the customer's original payment method rather than as store credit or gift cards.

The Shop Pay Installments transaction fee isn't returned to you when you issue a refund. Learn more about creating returns and refunds.

**Note:** Shop Pay Installments is available to eligible stores in the United States, Canada, and the United Kingdom.

### Eligibility requirements

Your store needs to meet the following requirements to activate Shop Pay Installments:

- You have both Shopify Payments and Shop Pay activated.
- You have only one Shopify Payments account in one market.
- To offer Shop Pay Installments as a payment option to customers in Canada, your store must meet the following requirements: Your primary business entity is located in Canada. You have a Canadian Shopify Payments account, with selling and payout currencies set to CAD.
- To offer Shop Pay Installments as a payment option to customers in the United States, your store must meet the following requirements: Your primary business entity is located in the United States or Puerto Rico. You have a United States Shopify Payments account, with selling and payout currencies set to USD.
- To offer Shop Pay Installments as a payment option to customers in the United Kingdom, your store must meet the following requirements: Your primary business entity is located in the United Kingdom. You have 





# Shop Pay Installments account suspensions

A United Kingdom Shopify Payments account, with selling and payout currencies set to GBP.

Your customers must also meet certain eligibility requirements.

**Note**

Stores with primary business entities in Puerto Rico are eligible to offer Shop Pay Installments as a payment method to customers in the United states. However, Shop Pay Installments isn't available to customers in Puerto Rico.

Shop Pay Installments is powered by Affirm. After you activate Shop Pay Installments, Affirm periodically reviews your online store to make sure that you're in compliance with their prohibited business policy. If you violate the policy, then a message stating that your Shop Pay Installments account is suspended displays in your admin.

The following are examples of some of the reasons your Shop Pay Installments account can be suspended:

- A password is required to access your online store.
- The primary currency of your online store isn't USD, CAD, or GBP.
- The primary language of your online store isn't English.
- Your store doesn't have an online website.
- Your business is primarily a Business-to-Business (B2B) service.
- Your business involves gambling, financial services, or another category that Affirm doesn't support.
- You're selling regulated products such as tobacco or drug paraphernalia.
- You're selling prohibited products such as currencies or weapons.

If your Shop Pay Installments account is suspended, then you can contact Shopify Support for more information or to appeal your status.

## Shop Pay Installments FAQ

**Note**

Shop Pay Installments is available to eligible stores in the United States, Canada, and the United Kingdom.

Use this page to find answers to frequently asked questions made by online store owners.

### Are there any additional costs to customers?

Depending on the installments


## Shop Pay Installments FAQs

An interest rate between 0-36% APR might apply to the customer's chosen order option (where available and subject to country, state, or provincial regulatory limitations). There are no additional charges or late fees beyond interest.

### Can I offer Shop Pay Installments in my retail store?

Yes, if you're selling at a retail location with Shopify POS in the United States, you can offer Shop Pay Installments for in-person checkouts. Rates and eligible purchase amounts are the same as online. [Learn how to set up Shop Pay Installments for POS.](https://example.com)

### Does using Shop Pay Installments impact my customer's credit score?

Creating a Shop Pay Installments account doesn’t impact a customer's credit score. However, the following might affect their credit score or rating:

- Making a purchase.
- Their payment history with Affirm.
- Credit usage and length of credit history.

### Are Shop Pay Installments transaction fees returned to me when I issue a refund?

No. When you refund an order paid with Shop Pay Installments, the payment goes back to the customer. The transaction fee isn't returned to you with the refund. [Learn more about creating returns and refunds.](https://example.com)

### What if a customer opens a dispute for an order paid with Shop Pay Installments?

If the customer's payment is captured, they can open a dispute with Affirm. Affirm will email your Shopify store owner if a dispute is filed. You won't receive a notification in your Shopify admin.

If you receive a dispute email from Affirm, you have 15 days to reply with any supporting evidence. Affirm will resolve the dispute within another 15 days, holding the disputed funds during this 30-day period.





## Shop Pay Installments FAQs

If Affirm resolves the dispute in your favor, then the funds are released back to the bank account that you use for Shopify Payments.

If Affirm resolves the dispute in favor of your customer, then the disputed funds are returned to the customer. There's no additional cost to you if the customer is refunded.

### Can I adjust the price range available for Shop Pay Installments orders?

No. Shop Pay Installments is available only for orders from $35 to $30,000 USD or CAD in the United States or Canada, and orders from £50 to £30,000 GBP in the United Kingdom, including discounts, shipping, and taxes. Some orders might require a down payment at checkout.

Learn more about available installment payment options for Shop Pay Installments customers.

### Can I choose which products Shop Pay Installments are available for?

No. Shop Pay Installments can't be customized for each product because Shop Pay Installments is available for all products in your store within the eligible price range, excluding gift cards and subscription products.

### Can customers purchase gift cards using Shop Pay Installments?

No. Customers can't buy gift cards using Shop Pay Installments.

### Can customers purchase subscription products using Shop Pay Installments?

No. Customers can't buy subscription products using Shop Pay Installments.

### How can I help customers that have a question or problem using Shop Pay Installments?

- If a customer has questions about their loan, making a payment, or managing their account, you can give them the link to Affirm’s Shop Pay Installments Help Center for customers in Canada, the United States, or the United Kingdom.
- If a customer has questions about Shop Pay or the Shop app, you can give them the link to Paying in installments with Shop Pay.

### How do I get paid?

After you've captured the payment for an order placed using Shop Pay Installments, you'll receive full payment for your order within 1 to 3 business days, excluding the fee incurred for us.


# Shop Pay Installments

Affirm is responsible for collecting installment payments from your customers. You get paid by Affirm and your payouts are sent to the same bank account that you use for Shopify Payments. Custom payout schedules don't affect Shop Pay Installments payouts.

Learn more about receiving payments through Shopify Payouts.

## How do I view orders made using Shop Pay Installments?

- From your Shopify admin, go to Orders.
- In the search bar, type "Shop Pay Installments".
- Review the list of orders placed using Shop Pay Installments.

## How do I view Shop Pay Installments transactions in my payouts?

- From your Shopify admin, go to Settings.
- Click Payments.
- In the Shopify Payments section, click View payouts.
- Click Transactions.
- Click More filters.
- Select Payment method, and then select Shop Pay Installments.
- Click Done.

## What happens when a customer returns an item paid for using Shop Pay Installments?

If the customer's refund amount is less than the amount remaining on their Shop Pay Installments balance, then the customer can expect one or both of the following:

- A smaller payment balance on the final payment.
- Less future payments on the remaining loan balance.

If the customer's refund amount is more than the amount remaining on their Shop Pay Installments balance, then the customer can expect to receive the difference as a refund to their original payment method. If the customer requests a refund for an order they've made monthly payments for, then their paid interest isn't refunded. Interest is the cost of borrowing, and isn't refundable.

Learn more about refunding an order.

## Can I edit an order paid with Shop Pay Installments?

No, you can't edit orders that were paid for using Shop Pay Installments. If you need to make changes to an order, then you can refund the original order and create a new order for your customer.

## What happens if I add an item to a


## Which payment methods are accepted?

Shop Pay Installments is available for purchases made using a credit (United States and Canada) and debit card (United States, Canada, United Kingdom). Capital One and Chase credit cards aren't accepted. Your customers that choose a monthly payment option can only pay with a debit card.

## Is Shop Pay Installments available outside of the United States, Canada, and the United Kingdom?

No, Shop Pay Installments is exclusively available for stores based in the United States, Canada, and the United Kingdom who meet eligibility requirements. To access Shop Pay Installments, go to the Shopify Payments settings on your store's Payments page.

In addition, customers must meet specific eligibility requirements, including having a billing address in the United States, Canada, or the United Kingdom and being signed up for Shop Pay.

Shop Pay Installments isn't currently available to stores or customers in countries other than the United States, Canada, and the United Kingdom.

## Getting paid for orders placed using Shop Pay Installments

After you've captured the payment for an order placed using Shop Pay Installments, you'll receive full payment for your order within 1 to 3 business days, excluding the fee incurred for using Shop Pay Installments. Your Shop Pay Installments payouts are included with Shopify Payments payouts. Affirm is responsible for collecting payments from your customers, and you aren't at risk if your customers stop making payments.

*Source: https://help.shopify.com/en/manual/payments/shop-pay-installments/getting-paid*


## View Shop Pay Installments transactions in your Shopify Payments payouts

You receive payment for orders paid using Shop Pay Installments and Shopify Payments transactions in the same payout. To view transactions that were made using Shop Pay Installments, you can filter the transactions on your payouts. Orders captured with Shop Pay Installments that are pending payout won't be visible on the Transactions page until after the order is paid out.

Learn more about receiving payments through Shopify Payouts.

### Steps:

- From your Shopify admin, go to Finance.
- Click Payouts.
- Click View order transactions.
- Click the icon.
- Click Add filter.
- Select the Payment method filter.
- Select Shop Pay Installments.

From your Shopify admin, go to Finance.

Click Payouts.

Click View order transactions.

Click the icon.

Click Add filter.

Select the Payment method filter.

Select Shop Pay Installments.

## Processing rates and fees for Shop Pay Installments

There's no cost to activate Shop Pay Installments on your store. When a customer uses Shop Pay Installments, you're charged a higher transaction fee because it also includes the standard Shopify Payments processing fee.

You can access information about the specific rates and fees applicable to Shop Pay and Shop Pay Installments from your Shopify admin.

### Steps:

- From your Shopify admin, go to Settings > Payments.
- In the Shopify Payments section, click Manage.
- Click Manage payment methods.
- Click View payment rates to view the rates that apply to different payment methods, including Shop Pay Installments.

From your Shopify admin, go to Settings > Payments.

In the Shopify Payments section, click Manage.

Click Manage p


# Shop Pay Installments

## Refunding Shop Pay Installments orders

Shop Pay Installments orders are refunded through Shopify Payments. If you issue a refund on an order that was paid for using Shop Pay Installments, then the refunded amount is deducted from your next available payout. Learn more about processing refunds with Shopify Payments.

### Note

If a customer requests a refund for an order that was paid for using Shop Pay Installments before August 29, 2025, then their refund might not be processed by deducting from your next available payout. Instead, the bank account associated with your Shopify Payments account might be debited to process the refund.

If the debit fails, then Shopify will recover the funds from your Shopify Payments balance at a later date. You will be notified by email before this occurs, and see this recovery on your Order Transactions page and in a payout as "Installments Balance Recovery." This is a payout adjustment, not a separate bank debit.

You can view these transactions by filtering your Order Transactions page for Shop Pay Installments payment method. If you need an order-level breakdown showing which specific orders contributed to the recovery amount, contact Shopify Support and request a CSV report. This recovery process is temporary and no action is required on your part.

## Managing payment disputes with Shop Pay Installments

If a customer opens a dispute with Affirm on a Shop Pay Installments transaction, then you receive a notification in your Shopify admin and an email stating that a dispute has been opened.

You can manage the dispute process from your Shopify admin by clicking Open response on the admin notification or the email that you receive. Shop Pay Installments disputes are managed in the same way that Shopify Payments disputes are managed. Learn more about disputes with Shopify Payments.


```markdown
## Shop Pay Installments

If you no longer want to offer Shop Pay Installments to your customers, then you can deactivate the payment method.

### Steps:

- From your Shopify admin, go to Settings > Payments.
- In the Shopify Payments section, click Manage.
- In the Shop section, turn off Shop Pay Installments, and then click Save.

From your Shopify admin, go to Settings > Payments.

In the Shopify Payments section, click Manage.

In the Shop section, turn off Shop Pay Installments, and then click Save.

### Shop Pay Installments marketing toolkit

Source: https://help.shopify.com/en/manual/payments/shop-pay-installments/marketing-toolkit

### Shop Pay Installments product page banner

Source: https://help.shopify.com/en/manual/payments/shop-pay-installments/product-banner

## Shop Pay Installments product page banner

The Shop Pay Installments banner informs customers about their options to pay in installments and is displayed below the price of your product in product pages. The information it displays varies based on the value of the product and the customer's eligibility.

By displaying product page banners, you provide customers with upfront information regarding their estimated loan amount before they proceed to checkout.

If you've installed a Shopify theme to your online store after January 31, 2022, then the product banner might already be added to your product pages. After you've activated Shop Pay Installments, you should check a product page on your online store for a banner that appears below the price of the product.

Consider adding the Shop sales channel to your Shopify admin to help you manage your brand presence on the Shop App and access features, such as sales insights. Learn more about Shop.

### Manually add the product page banner

If you're comfortable reading and editing theme code, then you can identify where to make changes.
```

# Update the product form

## Identify where to make changes

The code for the banner needs to be included inside every instance of the product form, which will look something like `{% form 'product', product ....` The product form can be found in various locations depending on your theme, however, the following are common locations:

- product-form.liquid
- featured-product-form.liquid
- product-template.liquid
- product.liquid

## Update the product form

**Tip:** Before making any changes, duplicate your theme and make changes in the duplicate so that you can more easily revert any changes that you make.

**Steps:**

- From your Shopify admin, go to Online Store > Themes.
- Find the theme you want to edit, click the … button to open the actions menu, and then click Edit code.
- Open the relevant file.
- Find the line that contains `{% form 'product', product`.
- Create a new line directly below and paste the following on that line:

```
{{ form | payment_terms }}
```

- Click Save.

- From the Shopify app, tap.
- In the Sales channels section, tap Online Store.
- Tap Manage themes.
- Find the theme you want to edit, click the … button to open the acti





# Activating Shop Pay Installments purchasing power

*Source: https://help.shopify.com/en/manual/payments/shop-pay-installments/purchasing-power*

The Shop Pay Installments purchasing power feature allows your customers to view their Shop Pay Installments payment options at the beginning of their purchase journey. This feature can help improve your conversion rates and increase the average order value.

### Activate Shop Pay Installments purchasing power

To activate Shop Pay Installments purchasing power, you need to add the following banners:

- Product page banner
- Cart page banner

### Shop Pay Installments purchasing power customer experience

Your customers can check their eligibility and purchasing power for Shop Pay Installments on product pages only for products with a value of at least 150 USD, or when the potential shopping cart value is at

# Third-party payment providers

To check their eligibility for the Shop Pay Installments, a customer goes through the following steps:

- The customer goes to the product page of the product that they want to buy.
- In the Shop Pay Installments product page banner, the customer clicks Check your purchasing power.
- The customer signs up or logs into their Shop Pay account.
- The customer clicks Check if you qualify to check their eligibility for Shop Pay Installments.
- The customer reviews all of the installment payment options that are available to them, and then clicks Continue to checkout.
- The customer chooses the installment payment option at checkout, and then makes their first payment at checkout.

## Using Adyen on Shopify

Adyen is a payment gateway for enterprise-level businesses to accept payments. For more information, refer to the Get started with Adyen and configuring third-party payment providers guides.

To ensure accurate data management, you can integrate Shopify, including Adyen's payments data, with your Enterprise Resource Planning (ERP) software. This integration ensures smoother data management and synchronization between your systems.

### Ineligible or incompatible features for using Adyen

Certain features are unavailable or incompatible with the Adyen on Shopify integration:

- Local payment methods (LPMs): Not all local payment methods offered by Adyen are available through the Adyen on Shopify integration.
- Shopify Checkout: To use Adyen on Shopify, you need to use Shopify Checkout. If you’re on the Shopify Plus plan, then you need to upgrade your checkout.

### Activate Adyen

Before you can activate Adyen, work with your Shopify Sales Representative or Shopify Customer Success Manager to


# Adyen Payment Integration with Shopify

To use Adyen with your Shopify store, you must receive approval, set up an account with Adyen, and then install and activate the payment app. You cannot activate the integration or process payments without an Adyen account.

## Steps:

- From your Shopify admin, go to Settings > Payments.
- In the Shopify Payments section, click Manage.
- Click Switch to a third-party provider, and then click Switch to a third-party provider again to confirm.
- Choose Adyen Payments - Credit Cards from the list of available payment providers.
- Click Manage account.
- If required, allow the Adyen payment extension to access and modify your store's data.
- From the Adyen Payment Configuration page, select the Adyen account you want to use with your Shopify store.
- Follow the instructions on the Adyen Customer Area to install the Adyen payments app for Shopify and test your integration.

From your Shopify admin, go to Settings > Payments.

In the Shopify Payments section, click Manage.

Click Switch to a third-party provider, and then click Switch to a third-party provider again to confirm.

Choose Adyen Payments - Credit Cards from the list of available payment providers.

Click Manage account.

If required, allow the Adyen payment extension to access and modify your store's data.

From the Adyen Payment Configuration page, select the Adyen account you want to use with your Shopify store.

Follow the instructions on the Adyen Customer Area to install the Adyen payments app for Shopify and test your integration.

## Reconciling Orders with Adyen

When an order is paid for using Adyen, Shopify sends a merchantReference number, a unique identifier, to Adyen for the transaction. You can use this number to reconcile orders. The merchantReference number consists of the Shopify store ID and the payment ID. This number has two parts: the Shopify store ID and the payment ID.

For example, the merchantReference…


# Reconciling Transactions with Adyen and Shopify

The merchant reference number might display as '12345-67890'. In this example, '12345' is the Shopify store ID and '67890' is the payment ID. The payment ID for a transaction is displayed in the order timeline in your Shopify admin.

To reconcile transactions, you can search your Shopify admin using the payment ID part of the merchant reference number. The search function returns the order associated with the payment ID.

When using the order timeline and payment ID to reconcile orders with transactions in Adyen, consider the following information:

- Finding an order's authorization key: The authorization key is no longer updated on the order timeline in your Shopify admin when a transaction is completed using Adyen. To retrieve the authorization key of an order, you must refer to your Adyen account.
- Pending payment status: Payments might take multiple days to process and if a response isn't received from the payment provider, then payments might display as Pending. When the payment status changes to Paid, you can fulfill the order.
- Expired payment status: If the payment status changes to Expired, then you need to confirm that the payment wasn't received in your Adyen account before requesting payment from your customer again. The payment status changes to "Expired" to indicate that it wasn't possible to process the payment.

## Adyen Support and Resources

Knowing who to contact for support, either Shopify or Adyen, can improve your experience and help you get answers faster when using Adyen on Shopify.

### Shopify Support Responsibilities

For general assistance with the Adyen integration on Shopify, including help with setup, configuration, and troubleshooting common issues, the Shopify Support team is your first point of contact. Shopify Support can assist with the following issues:

- Requesting access and activating the Adyen payment gateway on Shopify
- Technical issues related to the Adyen payment gateway on Shopify.
- Troubleshooting integration problems.
- Guidance on c


# Configuring and managing Adyen settings within Shopify

## Adyen Support responsibilities

For issues that are specific to your Adyen account, you should contact Adyen Support directly at support@adyen.com. This includes the following types of inquiries:

- Account verification and merchant onboarding.
- Compliance with regulations.
- Pricing and processing rates.
- Payout schedules, failed payouts, and other payout-related questions.
- Fraud prevention strategies and tools.
- Management of chargebacks and disputes.
- Detailed reporting and reconciliation needs.

## Resources

To learn more about Adyen and its integration with Shopify, you can refer to the following resources:

- Get started with Adyen
- Adyen Knowledge Help Center
- Adyen payments glossary
- Adyen payment extension for Shopify

## Configuring third-party payment providers

If you're not using Shopify Payments and you want to accept credit cards, then you can choose from over 100 credit card payment providers for your Shopify store.

You can activate or change a payment provider from the Payments page of your Shopify admin. Depending on the requirements of the payment provider, you might be required to submit and verify your bank account information with them so that your store can complete transactions. Contact your payment provider to confirm whether or not you can accept payments from your customers before providing your bank account information.

## Grow your business

If you need help setting up a third-party payment provider, then you can hire a Shopify Partner. Learn more about hiring a Shopify Partner.

## Activate a credit card payment provider

You can have only one credit card payment provider activated at a time. If you already have a provider activated, then you can change your credit card payment provider.

## Note

Only the store owner


## Add a Payment Provider

Here are the steps to add a payment provider:

- From your Shopify admin, go to Settings > Payments.
- Do one of the following:
    - If you have Shopify Payments active, then in the Shopify payments section, click Manage. At the bottom of the page, click Switch to a third-party provider, and then click Switch to a third-party provider again to confirm.
    - If you don't have Shopify Payments active, then in the Shopify payments section, click See all other providers.
    - If Shopify Payments isn't available in your country, then in the Payment providers section, click Choose a provider.
- Select the provider that you want to use from the list.
- Enter your account credentials for the provider that you selected.
- Click Activate.
- Click Save.

- From the Shopify app, tap > Settings.
- In the Store settings section, tap Payments.
- Do one of the following:
    - If you have Shopify Payments active, then in the Shopify payments section, tap Manage. At the bottom of the page, tap Switch to a third-party provider, and then tap Switch to a third-party provider again to confirm.
    - If you don't have Shopify Payments active, then in the Shopify payments section, tap See all other providers.
    - If Shopify Payments isn't available in your country, then in the Payment providers section, tap Choose a provider.
- Select the provider that you want to use from the list.
- Enter your account credentials for the provider that you selected.
- Tap Activate.
- Tap Save.

- From the Shopify app, tap > Settings.
- In the Store settings section, tap Payments.
- Do one of the following:


## Change your credit card payment provider

If you have Shopify Payments active, then in the Shopify payments section, tap Manage. At the bottom of the page, tap Switch to a third-party provider, and then tap Switch to a third-party provider again to confirm.

If you don't have Shopify Payments active, then in the Shopify payments section, tap See all other providers.

If Shopify Payments isn't available in your country, then in the Payment providers section, tap Choose a provider.

- Select the provider that you want to use from the list.
- Enter your account credentials for the provider that you selected.
- Tap Activate.
- Tap ✓.

From the Shopify app, tap > Settings.

In the Store settings section, tap Payments.

Do one of the following:

Select the provider that you want to use from the list.

Enter your account credentials for the provider that you selected.

Tap Activate.

Tap ✓.

**Note**

Before you use Shopify Payments, review the following requirements:

- Shopify Payments is only available to stores that operate in certain countries and regions. Learn more about which countries and regions are supported.
- To use Shopify Payments, you must secure your account by setting up two-step authentication. Learn more about setting up two-step authentication and account security in general. If you decide to deactivate two-step authentication in the future, then you expose your account and financial information to potential criminal attacks.

**Note**

Only the store owner can change the payment provider.

**Steps:**

- From your Shopify admin, go to Settings > Payments.
- Click Choose another provider.
- Select the provider that you want to use from the list.
- Enter your account credentials for the provider that you selected.
- Click Activate.
- Click Save.

From your Shopify admin, go to Settings > Payments.

Click Choose another provider.

Select the provider that you want to use from the list.

Enter your account credentials for the provider that you selected.

Click Activate.

Click Save.

- From


## Updating a third party payment provider

If you're currently using a third party payment provider, then you might need to update the connection between the provider and your Shopify account. Learn more about updating your payment provider.

The payment provider that you selected will now be active on your store. When you change your payment provider, your previous provider will be removed from your payment settings, but is available if you need it for cases such as order returns. If you want to process returns for orders placed using your previous payment provider, then don't remove your account credentials from the Payments page of your Shopify admin before switching providers.

To set up a payment provider:

- From the Shopify app, tap > Settings.
- In the Store settings section, tap Payments.
- Tap Choose another provider.
- Select the provider that you want to use from the list.
- Enter your account credentials for the provider that you selected.
- Tap Activate.
- Tap Save.


## Understanding payment gateway availability

When setting up payments on your Shopify store, it's important to select payment gateways and providers that are compatible and available in your geographical location. Given the diversity and specifics of regional and global payment solutions, frequent updates, and changes, it is crucial to refer directly to Shopify's comprehensive and updated listings.

Always use the Shopify payment gateways page as your primary resource for up-to-date and precise information about which payment solutions are available for your Shopify store. This page is regularly maintained and updated to reflect the latest options, ensuring you have access to the best tools for managing your store's payments effectively.

You can filter available payment providers by country or region to find detailed and updated information about which payment gateways are available in your store's location.

Steps:

- Go to Shopify's payment gateways page.
- Choose your location using the filter.
- View the list of available payment gateways for your selected location.

### Stripe availability in Shopify Payments regions

Shopify Payments is the only payment gateway designed and operated by Shopify. If it's supported in the country where your business is located, then Stripe won't be available for you to activate. This is because Stripe is Shopify Payments' banking partner. With Shopify Payments, you get the payment processing reliability of Stripe, in addition to the competitive advantages of a gateway that is both designed with Shopify merchants in mind, and fully integrated with our ecommerce features. Using a third-party payment gateway like Stripe means that you'd have to reconcile payment reporting and ma


# Payment Gateway Management

Most merchants incur an increase in their overall operating costs long term when using Stripe as a third-party payment gateway, even if their basic payment processing rates are lower, due to the disadvantages of not using Shopify Payments. Shopify Payments is trusted by millions of merchants, and provides you access to the following features and benefits depending on the country where your business is located.

- Buy with Prime
- Managed Markets
- Shop Campaigns
- Shop Pay Installments
- Shopify Balance
- Shopify Capital
- Shopify Collective
- Shopify Credit
- Shopify POS Terminal
- Shopify Protect
- Shopify Shipping insurance
- Displaying payment options on the POS idle screen.
- Exemption from third-party transaction fees.
- Full compatibility with pricing in local currencies.
- Full Shopify Payments gateway troubleshooting and management assistance from Shopify Support.
- Management of Chargebacks in the Shopify admin.
- Management of Payouts in the Shopify admin.
- Payout data in Shopify Analytics.

If you're in a Shopify Payments supported country and are in violation of Shopify Payments Terms of Service, then you can contact Shopify Support to request your eligibility be reviewed for enabling Stripe instead of Shopify Payments.

## FAQ

### How can I find out if a specific payment provider is supported in my country?

While specific details about each payment provider’s availability can vary, the best source for accurate and real-time updates is the Shopify payment gateways page.

### Are new payment gateways frequently added to Shopify?

Yes, Shopify consistently updates its list of available payment gateways to include new options and geographic expansions. Always check the Shopify payment gateways page for the most recent updates and additions.

### What should I do if the payment gateway I want isn't listed for my region?

If a desired payment gateway isn't listed for your region, then it might not be supported by Shopify at t


## Authorize.net payment provider

Authorize.net is a payment provider that lets you accept credit card payments on your Shopify store. Authorize.net is available to stores only in certain countries. For a list of supported countries, refer to payment information by country or region.

### Set up Authorize.net on your store

Authorize.net is available as a payment app in the Payments section of your Shopify admin. The Authorize.net payment app can't process draft orders or upsell offers. If you want to use these features with Authorize.net, then you must contact Shopify Support to use the legacy integration of the Authorize.net gateway. Learn more about Updating a third party payment provider.

Before you can activate Authorize.net to accept credit and debit card payments, you must deactivate test mode.

#### Deactivate test mode for Authorize.net

When you open an Authorize.net account, your gateway is in test mode by default. Authorize.net's test servers aren't compatible with Shopify, so you need to disable test mode for your Authorize.net account before you can start accepting payments.

##### Steps:

- From your Shopify admin, go to Settings > Payments.
- Log into the Merchant Interface at https://account.authorize.net/.
- Select Settings under Account in the main menu.
- In the Security Settings section, click Test Mode.
- To disable test mode for your account, click Turn Test OFF.

From your Shopify admin, go to Settings > Payments.

Log into the Merchant Interface at https://account.authorize.net/.

Select Settings under Account.





## Activate Authorize.net in Shopify

After you disable test mode, you can activate Authorize.net in your Shopify admin.

- From your Shopify admin, go to Settings > Payments.
- Take one of the following actions:
  - If you have Shopify Payments activated, then complete the following steps:
    - In the Shopify payments section, click Manage.
    - Click Manage payment methods.
    - Click Deactivate Shopify Payments.
    - Click See all other providers.
  - If you don't have Shopify Payments activated, then in the Shopify payments section, click See all other providers.
- If Shopify Payments isn't available in your country, then in the Payment providers section, click Choose a provider.


## Connecting Authorize.net to Shopify

To connect Authorize.net to your Shopify store:

- From your Shopify admin, go to Settings > Payments.
- In the Payment providers section, select Authorize.net from the list of providers.
- Click Install.
- Click Connect to Authorize.net.
- Enter your Authorize.net credentials, and then click Activate.
- Click Save.

Alternatively, from the Shopify app:

- Tap Settings.
- In the Store settings section, tap Payments.
- Take one of the following actions:
    - If you have Shopify Payments activated:
        - Tap Manage payment methods.
        - Tap Deactivate Shopify Payments.
        - Tap See all other providers.
    - If you don't have Shopify Payments activated:
        - In the Shopify payments section, tap See all other providers.
    - If Shopify Payments isn't available in your country:
        - In the Payment providers section, tap Choose a provider.
- In the Payment providers section, select Authorize.net from the list of providers.
- Tap Install.
- Tap Connect to Authorize.net.
- Enter your Authorize.net credentials, and then tap Activate.
- Tap Save.


## Authorize.net Setup

To set up Authorize.net, select Authorize.net from the list of providers.
- Tap Install.
- Tap Connect to Authorize.net.
- Enter your Authorize.net credentials, and then tap Activate.
- Tap Save.

From the Shopify app, tap > Settings.

In the Store settings section, tap Payments.

In the Payment providers section, select Authorize.net from the list of providers.

Tap Install.

Tap Connect to Authorize.net.

Enter your Authorize.net credentials, and then tap Activate.

Tap Save.

## Use Authorize.net in Test Mode

If you want to use Authorize.net in test mode, you need to sign up for an Authorize.net sandbox account. After you sign up for a sandbox account, you need to set up test mode in your Shopify admin.

### Steps:

- From your Shopify admin, go to Settings > Payments.
- In the Authorize.net section, click Edit.
- Check Use test mode and enter your sandbox credentials.
- Click Save.

From your Shopify admin, go to Settings > Payments.

In the Authorize.net section, click Edit.

Check Use test mode and enter your sandbox credentials.

Click Save.

- From the Shopify app, tap > Settings.
- In the Store settings section, tap Payments.
- In the Authorize.net section, tap Edit.
- Check Use test mode and enter your sandbox credentials.
- Tap Save.

From the Shopify app, tap > Settings.

In the Store settings section, tap Payments.

In the Authorize.net section, tap Edit.

Check Use test mode and enter your sandbox credentials.

Tap Save.

- From the Shopify app, tap > Settings.
- In the Store settings section, tap Payments.
- In the Authorize.net section, tap Edit.
- Check Use test mode and enter your sandbox credentials.
- Tap ✓.

From the Shopify app, tap > Settings.

In the Store settings section, tap Payments.

In the Authorize.net section, tap Edit.

Check Use test mode and enter your sandbox credentials.

Tap ✓.

You can now test your Authorize.net configuration by making a purchase on your store using one of the Authorize.net test card numbers.

## Authorize.net Troubleshooting

#### Refund fails because


# Required Fields and Authorize.net Refunds

When you refund an order in Shopify that was paid with Authorize.net, you might receive an error message such as "Bill To Last Name is required." This message means that one or more fields on your Authorize.net hosted payment form are set to required, which causes an error with Shopify orders. Before you can refund the order in Shopify, you need to go to the Hosted Payment Form in your Authorize.net account and set all the fields to not required. To find instructions for setting fields on your Hosted Payment Form, search the Authorize.net Support center.

## Where to find support for payments

You can contact your payment provider for support from the Payments section in your Shopify admin Settings.

- From your Shopify admin, go to Settings > Payments.
- Choose the payment provider you want to contact:
    - For your credit card payment provider, click Manage.
    - For additional payment methods, click the name of the provider.
- Click More actions > Contact provider.
- Enter your message, and then click Send.

**Note:** Support for ActiveMerchant payment providers can either be found on their website, or using the link provided in their About section.

## Updating a third party payment provider

**Note:** Starting July 7, 2025, some third party credit card integrations require you to update your third party payment method, or choose a new payment provider. From this date, if you don't update your third party payment provider or choose a new payment provider, then you won't be able to process new payments. If you receive a notification in the Payments section of your Shopify admin, then you must update your third party payment method to continue accepting payments.


```markdown
## Updating a Third Party Payment Provider

Most third party providers have created new integrations of their payment gateway, but if your current provider isn’t offering an update to their integration, then you must choose a new payment provider.

The method used to integrate third party providers with the Shopify platform is being updated in order to provide you with continuous service. If you’re using a third party payment provider and have not completed an update yet, then you receive a notification and a banner in your admin explaining that you need to update the integration to continue.

Most payment providers have new integrations that you can easily connect to your Shopify account. If you’re using a payment provider that doesn't offer an updated integration, then you must select a new payment provider.

### Considerations when updating a third party payment provider

When updating your third party payment provider, you should take the following into consideration:

- Third-party apps and tools: Minimal impact to third-party apps and tools is expected when you update your payment provider. It's recommended that you test any apps or tools - for example, subscription apps or enterprise resource planning (ERP) tools - that you're using to manage your payment processing to ensure no updates or changes are required.
- Support: Depending on the issue you encounter, support is provided by either Shopify or your payment provider. Support for installing, upgrading, or selecting a payment provider is provided by Shopify Support. Questions about the payment provider’s integration and features can be directed to your payment provider.
- Performing the update: You should update your payment provider during off-peak hours and when staff are available to check the payment provider update completes successfully. If you have a test store, it’s recommended that you test your payment provider integration on your test store, before installing the payment app on a live store.
```

## Updating Payment Providers

If the third party provider that you use to accept credit card payments has a new integration available, then you must re-connect your payment account with your Shopify store by installing their payment app. You receive a notification and banner in your Shopify admin stating that you must update your payment provider, so that you can begin the process.

### Steps:

- From the banner or notification in your Shopify admin, click Update.
- On the payment gateway page, click Install.
- On the payment gateway settings page, click Manage Account.
- Follow the instructions on your third party payment providers site to complete the installation.

If your payment provider updates successfully, then the banner stating that you must update your payment provider no longer displays in your Shopify admin. If the banner remains on your Shopify admin after you complete the process of updating your payment provider, then the process wasn't completed successfully and you must attempt to update the payment provider again.

### Reconciling Orders with a Third Party Payment App

To reconcile orders on your third party payment account, you can use the payment ID from the order timeline. The payment ID of an order is a unique identifier that allows you to match an order in your Shopify admin with the transaction in your payment provider account.

You can find the payment ID of an order in the order timeline, in the Payment was processed section and the Information from the gateway subsection. When using the order timeline to match orders in your Shopify admin with transactions in your payment provider account, consider the following information:

- Only the payment ID is sent to your payment provider. You can’t use the Order number or Order ID to match orders in your Shopify admin with transactions in your payment provider account. You can reconcile orders only using the payment ID as this is the only unique identifier sent to your Shopify admin from your payment provider.
- Finding an order

# Troubleshooting payment gateways

This section lists some common issues related to your store's payment systems and provides links to troubleshooting steps.

### Troubleshoot a customer's checkout

If a customer experiences payment errors when they try to checkout, then you can view the abandoned checkout history or the order timeline for more details.

### Troubleshoot Shopify Payments

If you're having trouble connecting your bank account to Shopify Payments, then review Information requirements for Shopify Payments. If you experience issues with the gateway after setup, then review the Shopify status page to confirm if there are any current outages.

If your Shopify Payments account is on hold, then review the banner message on the homepage of your Shopify admin for next steps and have the Shopify store owner check their email address.

### Basic troubleshooting for third-party payment gateways

If you experience issues connecting your third-party payment gateway, then try the following troubleshooting steps:

- s authorization key: The authorization key is no longer updated on the order timeline in your Shopify admin when a transaction is completed using a third party payment provider. To retrieve the authorization key of an order, you must refer to your third party payment provider account.
- Pending payment status: Payments might take longer than expected to process. If a response isn't received from the payment provider, then a payment might display as Pending. When the payment status changes to Paid, you can fulfill the order.
- Expired payment status: If the payment status changes to Expired, then you need to confirm that the payment wasn't received in your payment partner account before requesting payment from your customer again. The payment status changes to Expired to indicate that it wasn't possible to process the payment.





# Third-party payment gateway or services

## Amazon Pay

For resolutions to Amazon Pay issues, visit [Activate Amazon Pay](Amazon Pay).

## Apple Pay

For resolutions to Apple Pay issues, visit [Troubleshooting](Apple Pay).

## Authorize.net

For resolutions to Authorize.net issues, visit [Authorize.net Troubleshooting](Set up Authorize.net).

## Google Pay

For resolutions to Google Pay issues, visit [Troubleshooting](Google Pay).

## iDEAL (through Mollie)

For resolutions to iDEAL issues, visit [iDEAL payments](iDEAL payments).

## PayPal

For resolutions to PayPal issues, visit [Common issues](PayPal Express Checkout).

# Where to find support for payments

You can contact your payment provider for support from the Payments section in your Shopify admin Settings.

- From your Shopify admin, go to Settings > Payments.
- Choose the payment provider you want to contact.

From your Shopify admin, go to Settings > Payments.

Choose the payment provider you want to contact:

- For your credit card payment provider, click Manage.
- For additional payment methods, click the name of the provider.

- Click More actions > Contact provider.
- Enter your message, and then click Send.

Most third-party payment gateways require only an account ID and some form of password or security key to be entered into Shopify's settings. Many issues can be caused by these values being incorrect, so it's important to make sure the values are accurate.

- Check for additional setup steps. Third-party payment gateways can provide additional setup instructions. To complete any additional steps, go to the third-party provider's page. Learn more about configuring third-party payment providers.
- Contact your payment gateway. Most of the settings for your gateway are within your third-party payment gateway account, not your Shopify admin. Contact their support to make sure that the settings are configured correctly to connect with your Shopify account and that any test mode settings have been deactivated.





```markdown
## Subscriptions

*Source: https://help.shopify.com/en/manual/products/purchase-options/subscriptions*

### Considerations and payment gateways for subscription products

*Source: https://help.shopify.com/en/manual/products/purchase-options/subscriptions/considerations*

Learn about requirements and considerations for using subscription products on your store.

If you have a subscription app installed, then subscription information becomes available in the following areas of your Shopify admin:

- Customers list
- Customer profiles
- Product page
- Discounts
- Orders list
- Analytics

Products with subscription options also display additional information to your customers on your online storefront's product pages and checkout.

To view information about your subscriptions in your Shopify admin, you must be using a subscription app from the Shopify App Store, such as the free first-party Shopify Subscriptions app.

You can track subscription data in select reports. To view the data, you need to add the Purchase option filter or column. Subscription data is available in all sales reports.

### Considerations for subscription products

Review the following considerations for using subscription products on your store:

- Subscription products are supported only on the online store, Shopify POS, Shop, and custom storefront sales channels.
- Automatic discounts that you create in the Discounts section of your Shopify admin can be applied to subscription orders, ensuring that each order receives the specified discount.
- Shopify Scripts that apply discounts to subscription costs or shipping rates apply only to the first payment.
- Gift cards that are used to pay for subscriptions apply only to the first payment.
- Subscriptions can't be used 
```

# Supported subscription product payment gateways

To use third-party subscription apps, your store must use one of the following payment gateways:

- Shopify Payments
- PayPal Express
- Authorize.net
- Adyen
- Stripe

Payment gateway availability varies by region and terms of service.

## Shopify Payments

Consider the following benefits and limitations of using Shopify Payments with third-party subscription apps:

- Automatic card updates reduce payment failures or declines, especially when customers receive new cards.
- Customers can use accelerated checkouts, such as Shop Pay, Apple Pay, Google Pay, or PayPal, to purchase subscriptions.
- Customers can use only Shop Pay on some stores.
- Apple Pay support for subscriptions is limited to Visa and Mastercard.

## PayPal Express

Consider the following benefits and limitations of using PayPal Express with third-party subscription apps:

- Customers can use the PayPal Express gateway and PayPal as a wallet option.
- Third-party transaction fees are charged if Shopify Payments isn't activated on your store.

## Authorize.net

Consider the following benefits and limitations of using Authorize.net with third-party subscription apps:

- PayPal is the only wallet option.

- You must use one of the supported payment gateways for subscriptions.
- Customers can't use local payment methods to purchase subscriptions.
- Customer payment information is stored securely by Shopify. You can't access your customers' full credit card information after it's been entered.
- Customers are billed for their purchase the day after the subscription is due at 10:00 am in your store's local time.
- You can use shipping and delivery options to deliver subscription orders, including local delivery and pickup in store.
- The order edits API doesn't support subscriptions.
- Bundles aren't compatible with the Shopify Subscriptions app.
- Users require a role with the apps and sales channels store permission to access the subscription app.


```markdown
## Stripe

Consider the following benefits and limitations of using Stripe with third-party subscription apps:

- Available only to select merchants.
- You might be able to use Stripe as a wallet option if your store can't use Shopify Payments.

### Card auto updater for Shopify Payments

When a customer's card expires or is replaced, automatic card updates might be supported for Shopify Payments or other payment gateways.

#### Shopify Payments integration

- Automatic card updates: Shopify Payments collaborates with major card networks to automatically update saved card details when customers receive new cards.
- Benefits: Reduces the likelihood of payment failures or declines. Minimizes the need for you to collect new card details when a card is replaced.
- Availability: Automatic card updates are widely supported in the United States for major card networks, with international support varying.

#### Other supported payment gateways

If you use another supported gateway, you might need customers to update their payment details manually to continue being charged. You should confirm with your payment gateway whether you can automatically receive updated payment details from major card networks.

### Recurring shipments

When your customer selects an available shipping method on an order that includes subscriptions, that shipping method applies to the initial delivery of any subscriptions in the order as well as any one-time purchases. After the initial delivery, recurring shipments for subscriptions revert to the default shipping method for subscriptions.

When an order includes subscriptions, the Shipping method section includes the following additional sections:

- The First shipment section, where customers can select a shipping method for their order. This selection applies to the initial delivery of all items in the order, including subscriptions and one-time purchase items.
- The Recurr
```

## Shipping Payments

This section displays the shipping method, transit time, cost, and delivery frequency for each recurring shipment included in the order.

Your customers can choose from all available shipping rates that apply to the products in their order for the initial delivery.

The initial delivery shipping rate depends on whether the order contains only subscriptions, or both subscriptions and one-time purchase items, and on the origin of the shipping methods that apply to subscriptions. Consider the following factors:

- If you created shipping profiles in your Shopify admin for your subscriptions, then a single shipping rate applies to the entire order.
- If you created shipping profiles in your third-party subscriptions app, then the shipping rate is applied based on the following factors: When the order contains a combination of subscriptions and one-time purchases, the app's shipping rate is added to the customer's selected shipping rate for the one-time purchases. When the order contains subscriptions only, the third-party app's shipping rate applies to the order.

After the initial delivery, recurring shipments default to the least expensive available shipping method. Recurring shipments are billed and fulfilled separately, even if they have overlapping delivery dates. The delivery frequency of a recurring shipment excludes the estimated delivery window of the shipping method. For example, if a subscription ships on the 15th day of the month, and the shipping method has a 5-day delivery time, then the customer will receive their order in 19 days.

If your subscription delivery frequency is set to a specific day of the week or month, then the initial delivery still ships on that day of the week regardless of the order shipping method that was selected. For example, if your customer places an order on the first day of the month that includes a subscription that ships on the 15th day of every month, and selects an express 2-day shipping method, then the subscription


## Example of a checkout with subscriptions

For example, your store sells travel mugs and whole bean coffee by the pound. Your customers can purchase whole bean coffee by the pound as a one-time purchase, or as a subscription. You don't ship subscriptions on specific days of the week or month.

Your customer adds the following products to their cart:

- a coffee mug
- a pound of coffee to be delivered every 2 weeks

The customer proceeds to the checkout, which displays the following shipping methods in the First Shipment section:

- an Express method with a 1–2 day delivery time for $20 USD
- a Standard shipping method with a 5–8 day delivery time for $10 USD

The customer broke their favorite travel mug, and wants to get a replacement as soon as possible, so they choose Express shipping. They're charged $20 USD for the entire order.

In the Recurring Payments section, the customer can review the following shipping information for the pound of coffee in their order:

- the Standard shipping method and 5 to 8 business days delivery time
- that the cost of the initial delivery is Included, followed by a $10 USD charge every 2 weeks

The customer receives both the travel mug and a pound of coffee in 2 days, because the initial delivery shipping method was Express and your store doesn't ship subscriptions on a specific day of the month. Two weeks after placing their first order, they're charged $10 USD for the next pound of coffee, and then receive it after 5 days because the default least expensive shipping method was Standard.

## Customer checkout experience

If an order includes subscriptions, then the following additional information displays on the checkout:

- Delivery frequency displays under each subscription line item.
- The Shipping method section displays a shipping selection for the 


# Subscription Purchases and Analytics

Initial delivery, as well as additional information for the recurring shipments of subscriptions.

- The checkout displays a purchase option agreement. By proceeding to payment or reviewing their order, your customer confirms that they understand that they're purchasing a subscription.
- If the "Require a confirmation step" setting is checked in Settings > Checkout, then the order review page displays a notice reminding the customer that their order contains recurring charges for their subscriptions.

## Non-editable checkout wording for subscription purchases

If your store is on any plan other than Plus, then you can't remove or edit the following text that displays on the customer checkout for orders that contain subscription purchases. This wording can be found in the Checkout & system section in your theme content editor.

## Subscription analytics

You can track subscription data in select reports. To view the data, you need to add the Purchase option filter or column. Subscription data is available in all sales reports.

## Uninstalling a subscriptions app

If you uninstall a subscription app, then any subscription data, excluding subscription contracts and customer paym


# Managing subscriptions in your Shopify admin

*Source: https://help.shopify.com/en/manual/products/purchase-options/subscriptions/manage-subscriptions*

## Incorporating subscriptions into your e-commerce business strategy

*Source: https://help.shopify.com/en/manual/products/purchase-options/subscriptions/model-types*

Subscriptions offer customers a convenient, personalized, and cost-effective way to purchase desired items regularly, which can transform one-time customers into loyal customers. There are various subscription business models available, each catering to different customer needs and preferences.

### Benefits of subscriptions

Subscriptions can offer predictable revenue, increased customer loyalty, and opportunities for cross-selling and upselling:

- Predictable revenue: Streamline sales forecasting and inventory planning.
- Increase customer loyalty: Repeat customers spend more and are more cost-effective to retain.
- Upsell and cross-sell: Regular engagement makes it easier to personalize experiences and market additional products to customers.

### Set up subscriptions

You can set up subscription products on your store in either of the following ways:

- Choose from Shopify’s collection of checkout-integrated subscription apps, including the free first-party Shopify Subscriptions app.
- Build a custom solution using the subscription API. This option requires experience in using APIs.

### Subscription billing models

Consider one of the following billing models for your subscriptions:

- Pay-as-you-go: Customers pay on an ongoing basis. For example, monthly or bi-weekly.
- Pre-paid: Customers can make a one-time advance payment for a set number of months.





```markdown
## Setting up subscriptions

Before you complete any of the set up steps in your Shopify admin, you need to follow the setup instructions in your chosen subscription app from the Shopify App Store, such as the free first-party Shopify Subscriptions app.

After you set up your subscription app, you need to set up subscriptions on your products, and add a subscription cancellation policy.

### Subscription products

Subscription-only products without a one-time purchase option can be sold only on the Online store sales channel.

If a product or any of its variants have a subscription applied to it, then its subscription details are displayed in the Purchase options section on the product details page of your Shopify admin.

You can limit your subscription products to being sold only as a subscription, or you can activate both subscription and one-time purchases.

#### Steps:

- From your Shopify admin, go to Products.
- Click the product that you want to manage the subscription of.
- Select whether to sell the product as a subscription only. To sell the product as a subscription only, check Only sell this product as a subscription. To sell the product as one-time purchases as well as subscriptions, uncheck Only sell this product as a subscription.

From your Shopify admin, go to Products.

Click the product that you want to manage the subscription of.

Select whether to sell the product as a subscription only.

### Adding a subscription policy

If you have set up a subscription, then a new purchase options
```

# Shopify Subscriptions

Cancellation policy is added to your store automatically. This policy is linked in the checkout footer as a subscription policy. If the policy in your Shopify admin settings is empty, then a generated template is displayed to customers. Add or edit your store policies to update the subscription policy that's displayed to your customers.

## Filtering and editing your reports

You can filter your reports to display the specific information that you need. You can also add or remove columns in your reports using the Metrics and Dimensions menus in the configuration panel.

Any filters or edits that you apply are temporary, but you can save your filtered and edited reports as custom reports.

### Note

You can display your report data in a currency other than your store default. To display report data in another currency, click the selector and then select a currency.

The currency conversion rate used is based on the historical rate on the day of the transaction.

### Overview of Shopify Analytics filters

A filter is a statement that must be true for something to pass through it, and everything else is blocked or hidden.

For example, you can use Billing country is Australia as a filter in a sales report. In this case, the report includes only the sales that were made to Australia. All the other sales are left out of the report.

For another example, you can use Billing country is not Australia. If a sales report uses this filter, then the report displays all your sales worldwide, except for any sales in Australia. The Australian sales are left out of the report.


## Filters in Reports

You can use the Filters menu in the configuration panel to filter your report. You can also apply filters by modifying the report's ShopifyQL query.

### Components of a Filter

A filter is always made up of three components in the following order:

name > operator > values

- The name identifies a specific filter and corresponds with a column. For example: Billing city.
- The operator compares the values that you specify to the actual data. Depending on the filter that you select, there are a number of operators available to choose from. The 'is' operator requires an exact match, behaving as an equals sign.
- The values are the specific words or numbers that you want to filter on. For example: Australia, or Toronto or New York.

For the example filter Billing country is Australia:

- Billing country is the name
- is is the operator
- Australia is the value

Here are a few more examples of filters:

- Sales channel is Point of Sale: A report that uses this filter includes only Point of Sale orders. Sales through other channels are left out.
- Product type is not Bracelet: A report that uses this filter includes the data for any product, except bracelets.

### Using More Than One Filter

You can set up more than one filter for a report using the Filters menu in the configuration panel. By default, the report's Date range is set up as a filter, but you can click or tap ⊕ to add additional filters to the report.

If a filter has one name component, but has more than one value, then use the 'one of' type of operator, so that data is included in the report if any of the selected values match. For example:

- Billing city is one of Toronto or Ne

## Filter your reports

You can filter reports to narrow down the information that is included by default. For example, you can add a filter to display only sales for a specific sales channel, or to a specific shipping area.

Some reports can't be filtered.

### Steps:

- From your Shopify admin, go to Analytics > Reports.
- Click the report that you want to add a filter to.
- In the configuration panel, click ⊕ in the Filters menu.
- From the menu, select a filter to add to the report. The filters are grouped by category.
- Customize your new filter: Click the default operator to select a new operator from the list. Click Add value, and then type any value that you want to filter by or select a value from the drop-down list. The drop-down menu displays values that are relevant to the report and time range, even if those values aren’t currently displayed in the report. If you want to filter by a value that is empty, then select None to indicate that the value isn't applicable. Click Apply.
- Optional: If you want to set up more filters, then click ⊕ and set up more of them. 

w York City: In a report with this filter, data is displayed for both Toronto and New York City sales.
- Billing city is not one of Toronto or New York City: In a report with this filter, data is displayed for everything, except Toronto and New York City sales.
- Billing city is Toronto and Sales channel is Online Store: In a report with these filters, data is included only for sales to Toronto that were made in the online store. Toronto POS sales aren't included. Neither are online store sales to New York.





# Adding and Removing Filters

Only if all the filters match.

From your Shopify admin, go to Analytics > Reports.

Click the report that you want to add a filter to.

In the configuration panel, click ⊕ in the Filters menu.

From the menu, select a filter to add to the report. The filters are grouped by category.

Customize your new filter.

Optional: If you want to set up more filters, then click ⊕ and set up more of them. If the filters use different name operators, then data is included only if all the filters match.

If you want to save the filtered report for future use, then click Save as, enter a name, and click Save. You can then open your custom report from the Reports page.

## Remove filters

If you don't want to use a filter any more, then you can permanently remove it. You can't recover filters, so if you have set up a complex filter, then you might want to save the report with a new name.

To remove a filter, click the trashbin icon beside it in the Filters menu of the configuration panel.

## Example: Filter the Sales over time report

The Total sales over time report displays your sales across all your sales channels. You can limit your sales data to your Online Channel only, and display all sales except for the sales of a particular product.

### Steps:

- From the Shopify admin, open the Total sales over timereport.
- In the configuration panel, click ⊕ in the Filters menu.
- In the Select filter drop-down menu, select Sales channel. You don’t have to select the is operator, because it’s the default.
- In the Select value field, select Online Store.
- Click Apply.

The report now includes only sales through the Online Store channel.

You can also filter the data further to include sales in that channel for all but one specific product (for example, Dock Shoes):

- In the configuration panel, click ⊕ in the Filters menu.
- In the Select filter drop-down menu for the second filter, select Product title.
- Click the is operator, and then select is not to exclude a value.


## Add or remove columns in your reports

You can add and remove columns in the data table of most reports to include more or less information than is displayed by default. You can add or remove columns by adjusting which metrics and dimensions are included in your report using the configuration panel.

### Steps:

- From your Shopify admin, go to Analytics > Reports.
- Click the report that you want to customize.
- Do any of the following actions:
  - To add columns to the data table, use the Metrics or Dimensions menus in the configuration panel and click ⊕. Then, select the column that you want to add.
  - To remove columns from the data table, click the trash bin icon next to the Metric or Dimension that you want to remove.

From your Shopify admin, go to Analytics > Reports.

Click the report that you want to customize.

Do any of the following actions:

If you want to save the edited report for future use, then click Save as, enter a name, and click Save. You can then open your custom report from the Reports page.

#### Example: Add a column to the Sessions by referrer report

If you're referencing the Sessions by referrer report and you want more specific details about your referrers, then you can add Referrer site as a column in the report's data table. Referrer site is a dimension, so you can add it to the data table using the Dimensions menu.

##### Steps:

- From the Shopify admin, open the Sessions by referrer report.
- In the configuration panel, click ⊕ in the Dimensions menu.
- In the Select dimension drop-down menu, select Referrer site.
- Click Apply.

The report now displays the column that you added and the si


# Relationships between metrics and dimensions in reports

As you customize your reports, certain options in the Metrics or Dimensions menus become unavailable to add to your report. This is due to the relationship between the metrics and dimensions that you select, as Shopify Analytics intelligently limits the available options based on the metrics and dimensions already added to the report. This ensures that you can't create reports with incompatible data combinations.

For example, if your selected metric is Average order value, then you can add dimensions such as Month or Product title, as that information is collected in the same sales dataset. However, you can't add Credit card type as a dimension, because that information is collected as part of the payments dataset, and isn't related to average order value sales data. If you want to display your data grouped by the Credit card type dimension, then you need to select a relevant payments-related metric to display, such as Gross payments or Transaction amount.

Incompatible metrics and dimensions are greyed-out in their respective configuration panel menus, with a message that the metric or dimension is "Not available given the existing selection". In the ShopifyQL query editor, adding an incompatible metric or dimension to your query displays an error, with guidance on how to resolve the issue.

## Customizing the number of items in visualizations

Visualizations display a default number of items for the primary dimension in the report. For example, the Total sales by product report displays up to 5 products in the default simple horizontal bar graph visualization.

Using the configuration panel, you can display a custom number of items when selecting a supported visualization type. The following visualization types don't support customizing the number of items in the visualization:

- Display metric
- List by metric
- Histogram (frequency)
- RFM Grid
- Funnel



```markdown
## Customizing the Number of Items Displayed in Visualizations

The customization option to display a specific number of items is available when using at least one categorical dimension in your report. Categorical dimensions are not associated with time, such as products, channels, or regions. For example, you can change the Total sales by product report's default bar graph to display the top 10 products instead of the top 5. 

However, the Total sales over time report doesn't have this customization option by default, because the default primary dimension is Day, which is a time-based dimension. To add the option to customize the number of items in the visualization to that report, you'd need to add a categorical dimension, such as Discount name or Product type, to the report.

To customize the number of items displayed in a visualization, in the Visualizations menu, click or tap the option for the selected visualization type. Depending on the selected visualization type, you can adjust the following settings:

- **Items shown:** You can click the + or - icons to add or subtract the displayed number of items in the visualization by 1. You can also click the number in the center to set a specific number of items, and then click Apply to refresh the visualization.
- **Remaining items:** You can select how you want all the remaining items not included in the visualized set to display. You can choose from the following options:
    - **Hide:** Select to hide the rows of data not included in the visualization from the data table. For example, if you choose to display only the top 3 products in a visualization, then you can hide all other products from the data table as well. The Summary and group total values still include data from the full dataset, but the excluded rows are omitted from the visualization and data table.
    - **Group:** Select to group all items not included in your custom visualization set as a miscellaneous "Other" group, which applies to both the visualization and data table. This can be useful for focusing your visualization on your key contributors without completely excluding the data from the dataset.
```

## Grouping and Ranking Options

When displaying data, you can choose how to handle numerous items. For example, you can display your top 3 products and group all other product sales as 1 extra "Other" item in your report. This grouping into "Other" only applies to the first 2 categorical dimensions. The report hides the remainder by default for any additional dimensions.

**List:** Select this option to display all remaining items as rows in a data table. For example, if you choose to display only the top 3 products in a visualization, you can still include all other products in the data table.

**Ranking:** When you select the option to group or hide remaining items, you can select the type of ranking system for the displayed dataset. This doesn't affect data sort order, and you must select ascending or descending sort order from the data table. You can choose from the following ranking styles:

*   **Top per group:** Displays the top number of items within each group. For example, displaying the 3 top-selling products by week shows the top 3 products per week, which can change weekly, for all weeks in the date range. Week 1 might display Product A, B, and C; Week 2 might display Product A, D, and E; Week 3 might display Product D, C, and A, and so on.
*   **Top overall:** Displays the top overall items within the selected date range for each group. For example, displaying the 3 top-selling products per week shows the overall top 3 products for the selected date range of weeks, grouped by week. If Products A, C, and D were the overall top-selling 3 items over the date range, the report would display data for Product A and C for Week 1, data for Product A and D for Week 2, data for Product A and D for Week 3, and so on.

Some supported visualization types won't include certain customization settings because those customizations aren't supported by that type of visualization. For example, a Donut visualization…


# Selling subscriptions on Shopify POS

You can sell subscription products to your customers both online and in-store using the Shopify Subscriptions app or a compatible third-party subscription app on the Shopify POS.

This allows in-store customers to purchase and manage subscription-based products with the same flexibility as buying online.

### Requirements for selling subscription products on Shopify POS

To sell subscriptions in-store using Shopify POS, you need to meet the following requirements:

- You need to install the Shopify Subscriptions app or a compatible third-party subscription app on your store.
- You need to assign subscriptions to your products and add a subscription cancellation policy in

n always groups the remainder of items as "Other", and so won't display the Remaining items option to change it.

Additionally, the Remaining items and Rankingsettings don't display when using a flat table. These settings also display only data for the first 2 categorical dimensions.

You can also use the ShopifyQL query editor to customize the TOP N value of the visualization and data table.

## Uncustomizable reports

Not every report has the option to be filtered or edited. Uncustomizable reports won't display a filter or columns icon, indicating that the report must include specific data by default. However, you can still set the time ranges for all reports.

The following reports can't be filtered or edited:

- All default reports in the Finance category, except for the United States sales tax report (can edit filters and columns).
- All default reports in the Fraud category.
- All default reports in the Orders category, except for the Shipping labels report (can edit filters and columns) and Shipping labels over time report (can edit filters).
- The Web Performance report.

*Source: https://help.shopify.com/en/manual/sell-in-person/shopify-pos/payment-management/subscriptions*


# Shopify Subscriptions on POS

Before you offer subscription payments to your customers, review the following considerations:

- You can sell only your existing subscriptions in the Shopify POS. If you want to create or edit a subscription, then you need to manage this in your chosen subscription app in your Shopify admin.
- An order that contains a subscription can only be purchased by a supported credit card, debit card, or a digital wallet, such as Apple Pay, Google Pay, and Samsung Pay. If a customer wants to purchase other items in the order with a different payment method, then you need to create a separate order.
- The following card brands can be used for checking out subscription orders: Visa, Mastercard, AMEX, and Discover. Co-branded cards that run through these networks are also allowed.
- Gift cards can't be used as a payment method for subscriptions sold on the Shopify POS.
- The Shopify POS doesn't support split payment for subscriptions.
- You can't combine subscriptions with other purchase options.
- You can use the Customer View app on an Android device to allow customers to review and consent to subscription and cancellation policies on your customer-facing display during checkout. The Customer View app must be on the 2.15 version or higher.
- Subscription products sold on the Shopify POS can only have a recurring shipping address within the same shipping zone.
- You can't offer ship and carry out on orders that contain subscriptions on Shopify POS.

Learn more about considerations for subscription products.

## Shopify Subscriptions

When a customer wants to purchase a subscription in-store, you can process it on Shopify POS using the Shopify Subscriptions app.

### Add the Shopify Subscriptions tile to your POS device

To quickly access the Shopify Subscriptions app on your Shopify POS, you can

# Shopify Subscriptions POS Extension

You can manage the Shopify Subscriptions POS extension across all of your retail locations from your Shopify admin. To learn more, refer to Activate apps using POS UI Extensions.

## Steps:

- In the Shopify POS app, tap Add tile on the smart grid.
- Tap App, and then tap Shopify Subscriptions.
- Next to Shopify Subscriptions, tap Add.
- Tap Save.

## Sell a subscription using Shopify Subscriptions

- From the Shopify POS, add a product to the cart. The line item Purchase options available appears under the product in the cart if purchase options, such as subscriptions, are available.
- To assign a subscription to the product, complete one of the following actions: Tap the product in the cart, and then tap Subscriptions. Tap the Shopify Subscriptions tile on the smart grid.
- Select a subscription type, and then tap Save.
- In the Shopify POS cart, add a customer.
- To add a shipping address, in the POS cart, complete one of the following actions: If the customer has a shipping address saved, then select it from the list and tap Save. If no shipping address is saved, then tap Add shipping address and enter the address details.
- Enter a billing address in the available fields, or activate Billing same as shipping to use the same address. For digital products or services, only a billing address is required.
- Tap Checkout.
- Select the Credit/debit card payment method for the order.
- Let the customer review the subscription and cancellation policy. If the customer wants to proceed with the order, tap Confirm.
- Process the Credit/debit card payment for the order.
- Optional: Select a receipt type for the proof of purchase. Whichever receipt option you select, the customer automatically receives a separate confirmation email that lets them view and manage their subscription. Learn more about subscription management for customers.
- Tap Done.

From the Shopify POS, add a product to th


```markdown
## Managing billing

*Source: https://help.shopify.com/en/manual/organization-settings/billing*

### Billing preferences for Plus plan organizations

*Source: https://help.shopify.com/en/manual/organization-settings/billing/billing-preferences*

## Billing preferences for Plus plan organizations

##### Note

To access the Billing section of your Shopify admin settings for your organization, you need to have a user role with organization-level Billing permission.

For organizations on the Plus plan, a single payment method is used to pay for all charges created by any store in your organization. When you add a new store to your organization, all charges related to that store are added to your organization bill. Individual charg

e cart. The line item Purchase options available appears under the product in the cart if purchase options, such as subscriptions, are available.

To assign a subscription to the product, complete one of the following actions:

Select a subscription type, and then tap Save.

In the Shopify POS cart, add a customer.

To add a shipping address, in the POS cart, complete one of the following actions:

Enter a billing address in the available fields, or activate Billing same as shipping to use the same address. For digital products or services, only a billing address is required.

Tap Checkout.

Select the Credit/debit card payment method for the order.

Let the customer review the subscription and cancellation policy. If the customer wants to proceed with the order, tap Confirm.

Process the Credit/debit card payment for the order.

Optional: Select a receipt type for the proof of purchase. Whichever receipt option you select, the customer automatically receives a separate confirmation email that lets them view and manage their subscription. Learn more about subscription management for customers.

Tap Done.

# Your account

*Source: https://help.shopify.com/en/manual/your-account*
```

# Payment methods

A single payment method is used to pay for all charges created by any store in your organization. When you add a new store to your organization, all charges related to that store are added to your organization bill.

## Add or replace a bank account

To update your bank account, you need the Pay bills and edit preferences, including payment methods permission.

### Note

By entering your bank account information, you authorize Shopify or its agents to deposit and withdraw funds from your bank account by using the Automated Clearing House (ACH) network to verify your account and pay your bills.

### Steps:

- From your Shopify admin, go to Settings.
- In the Organization section, click Billing.
- Click Billing profile.
- In the Payment methods section, do one of the following: To add a new bank account, click Add payment method. To replace a bank account, click the… button, and then click Replace.
- Enter the bank account number and routing number of the bank account.
- Enter the store owner's name and select whether the account type is Private or Business.
- Click Start verification.

From your Shopify admin, go to Settings.

In the Organization section, click Billing.

Click Billing profile.

In the Payment methods section, do one of the following:

Enter the bank account number and routing number of the bank account.

Enter the store owner's name and select whether the account type is Private or Business.

Click Start verification.

In the next 1 to 3 business days, Shopify deposits two small amounts of less than $1 USD to your organization's bank account to verify your information. After these deposits have been made, you need to verify your organization's bank account.

## Verify a bank account

- From your Shopify admin, go to Settings.
- In the Organization section, click B


# Billing preferences for stores in your organization

## Accessing Billing Settings

To access the Billing section of your Shopify admin settings for your organization, you need to have a user role with organization-level Billing permission.

If your organization isn't on the Shopify Plus plan, then each store in your organization is billed and invoiced separately. You can manage payment and review payment methods for your organization, and billing information for each store in your organization from the Billing section of your Shopify admin. 

Learn more about available payment methods for your bills.

## Manage payment methods

You can add and manage backup payment methods for your organization and update your payment methods at any time.

## Complete verification

- Click Billing profile.
- In the Payment methods section, click Complete verification.
- Click Complete verification.

When verification is complete, the bank account is listed in the Payment methods section.

A message is displayed if verification wasn't successful. Verify with your bank that your account information is correct before trying again.

## Address and currency

Your organization's address and currency are specified by your Shopify Plus contract. If you need to edit this information, then contact Shopify Plus Support.

## Taxes

If your organization address is located within a region where Shopify is required by law to charge taxes on your account charges, then the charges are displayed in your organization's bill. Additionally, if your organization address is located in a jurisdiction that allows or requires providing a tax ID number, then you can add your tax ID number in Billing > Billing profile.

*Source: https://help.shopify.com/en/manual/organization-settings/billing/manage-store-billing*


## Manage Billing profiles

Each store's Billing profile displays the following information:

- Billing address
- Billing currency
- Store Tax ID is unique to each store in your organization.

If your organization address is located within a region where Shopify is required by law to charge taxes on your account charges, then the charges are displayed in your organization's bill. Additionally, if your organization address is located in a jurisdiction that allows or requires providing a tax ID number, then you can add your tax ID number in Billing > Billing profile in your Shopify admin settings.

You can update the billing address and Tax ID for each store in your organization in the store's General settings.

### Steps:

- From your Shopify admin, go to Settings > Billing.
- In the Store billing section, select the store that you want to review.
- Click Billing Profile.
- In the Address and currency section, you can:
  - Click Manage to change your billing address.
  - In the Tax ID section, click Replace to change your VAT.
  - If you can use more than one currency in your location, then you can tap Manage to select a different billing currency.
- Save your changes.

## Manage subscriptions

In the Subscriptions section of a store’s billing page, you can view active Shopify plan and app subscriptions for each store. You can select a subscription to upgrade or downgrade an app, uninstall an app, or update your plan.

### Steps:

- From your Shopify admin, go to Settings > Billing.
- In the Store billing section, select the store that you want to review.
- In the Subscriptions section, you 


# Viewing bills and charges for your organization

You can view your current and past billing information for your organization from the Billing section of your Shopify admin settings. For more information about your bill, refer to Types of charges on your Shopify bill.

## Current billing cycle information

The Current billing cycle section of the Billing page contains the following information:

- Bank account: the bank and last four digits of your account.
- Credit card: the card type and last four digits of the card.
- PayPal: indicates that PayPal is used for payments and the PayPal email address.
- UPI (India only): indicates that UPI is used for payments and the UPI username.
- Manual payments: indicates that payments are made manually.

## Current billing cycle detailed information

The detailed view of a bill contains the following types of charges.

## View bills

You can review your current billing cycle or past bills in your Shopify admin. You can also review archived bills. Bills are archived if either of the following are true:

- A store had bills before it joined your organization.
- A store had bills before your organization's billing was transferred to an organization.

**Note:** To access the Billing section of your Shopify admin settings for your organization, you need to have a user role with organization-level Billing permission.





```markdown
## Reviewing Shopify Bills

To review your bills, navigate to Settings > Billing in your Shopify admin. You can:

- View detailed information about charges on your current bill by clicking "View current charges" in the "Current billing cycle" section.
- Review past bills in the bill index.
- Click on past bills to review past charges.
- Click "View archive" to access archived bills.
- Select the store you want to review in the "Store billing" section.
- Review your current billing period and total charges in the "Current billing cycle" section. Click "View details" for detailed information.
- View paid, open, failed, and processing bills in the "Past bills" section.
- Review subscription charges by clicking "Subscriptions".

#### Exporting Bill History

You can export bills as a comma-separated value (CSV) file.

##### Steps:

- Go to Settings > Billing in your Shopify admin.
- To export the current page of bills or bills within a date range:
    - Click "Export bills".
    - Select the grouping of bills you want to export.
    - Click "Export bills".
- To export specific bills:
    - Select the bills you want to export.
    - Click "Export selected bills".
```

# Exporting and Creating Expense Reports

To export bills, do the following:

1.  Click Export bills.
2.  Select the grouping of bills that you want to export.
3.  Click Export bills.

To export specific bills, do the following:

1.  Select the bills that you want to export.
2.  Click Export selected bills.

From your Shopify admin, go to Settings > Billing.

In the Store billing section, select the store that you want to review.

## Create an Expense Report

You can create an expense report for your organization from your past charges based on their respective charge dates. This report includes details such as stores, charge categories, and date range. The expense report CSV file is sent to the email address associated with your Shopify account.

Your expense report provides the following details about your organization:

- Bill date: This is the date when the charge was added to a bill, taxes were calculated, and payment was processed. For instance, if you bought a shipping label on November 14, but it was included in a billing cycle ending on November 28, then the bill date is November 28.
- Charge category: Examples include App, Subscription, Shipping, and Transaction Fees.
- Charge date: This is the date when the charge was initiated. For example, if you purchased a shipping label on November 14, then the charge date is November 14.
- Store name: Displays the names of either all selected stores or specific ones that you chose to incorporate in the details of your expense report.

### Steps:

1.  From your Shopify admin, go to Settings > Billing.
2.  In the Past bills section, click…and then click Create expense report.
3.  In the Expense Report page, customize your report by selecting specific stores, charge categories, and dates.

From your Shopify admin, go to Settings > Billing.

In the Past bills section, click…and then click Create expense report.

In the Expense Report page, customize your report by selecting specific stores, charge categories, and dates.

- In the Report details section, use the Stores menu to search for or select specific stores.


## Organization permissions

Organization permissions grant access to different areas of the Shopify admin to manage organization-level tasks, including changes to stores where those users don't have store permissions.

You can assign organization permissions to roles with the Organization role category.

##### Plan requirement

Custom organization-level roles are available only for organizations on the Shopify Plus plan.

- In theReport details section, use theStores menu to search for or select specific stores.
- In theReport details section, use theCharge categories menu to search for or select charge categories.
- In theDate range section, use theDuration menu to create an expense report from the past 7, 30, 90, or 365 days. You can also select a custom start and end date.
- After you've configured your report, click Export report.

From your Shopify admin, go to Settings > Billing.

In theStore billing section, select the store that you want to review.

In thePast bills section, click…, and then click Create expense report.

In theExpense Report page, customize your report by selecting specific stores, charge categories, and dates.

From your Shopify admin, go to Settings > Billing.

In theStore billing section, select the store that you want to review.

In thePast bills section, click…, and then click Create expense report.

In theExpense Report page, customize your report by selecting specific stores, charge categories, and dates.





# Organization Permissions

You can assign the following organization permissions to a role in the Organization role category.

## Stores

The Stores organization permission allows users to manage the stores in your organization. A user role with this permission can create new stores and approve any additional plan fees that might be needed for the store.

For example, if you create a store that isn’t covered by your contract, then a user with an organization role with the Stores organization permission can approve the fee for the new store.

This permission doesn't allow users to approve the following fees:

- Contract fees
- App fees

## Business Entities

The Business entities organization permission allows users to access business entities for your organization. This permission contains the following granular permissions.

## Billing

### Note

The Billing organization permissions aren't the same as the Finance store permissions. Billing organization permissions grant access to billing for the entire organization, not just specific stores.

The Billing organization permission allows users to view bills and billing preferences for the organization, including payment methods.

## Analytics Overview

The Analytics overview organization permission allows users to view sales and order data. A user with this permission can perform the following tasks:

- View sales and order data for all stores in the organization.
- View sales and order data for specific stores.
- Access detailed reports from within a store's Shopify admin.

Users with this permission can view aggregate data for all stores across an organization in the Shopify admin. To view detailed reports in a store's Shopify admin, the user role must have the Reports store permission for that store.

Users with this permission can also access analytics and report data for multiple stores. Learn more about multi-store reporting for your organization.

## Feature Test Drives

The Feature test drives organization permission allows users to access.


## Managing business entities

Business entity management is in early access and is available only for certain organizations on the Plus and enterprise commerce plans.

As your business grows, your business structure might change. When your business changes, you need to update the business details required for your type of business. For example, if you expand your business into international markets, then you need to provide information for Shopify Payments for the markets that you're expanding into.

You can update your business information and add new business entities from the Settings > Organization page of your Shopify admin in the Business entities section.

### Considerations

Review the following considerations for managing business entities from your Shopify admin:

- Business entity management is available only for organizations on the Plus and enterprise commerce plans.
- You can sell products from multiple business entities on a single store. 
- The information required for your entity depends on the country where your store is operating from. Refer to the list of requirements for each supported country for Shopify Payments.
- Each time that a user reveals sensitive information related to your business entity, the action is logged in the User management activity log on the Users > Security page of your Shopify admin settings.
- When selling with business entities, you need to add a new market for each entity.

### User permission requirements

The following users can view and manage business entities:

- The organization owner
- Users with the Organization administrator organization role
- Users with Business entities organization permissions

If your store uses Shopify Payments, then

## Manage business entities

Eligible users can view and manage your organization's business entities from the Settings > Organization page of your Shopify admin.

Your business entity must include the following information:

- The country your business is operating from
- The type of business that you're operating
- The details of your business, such as registered business name and address
- Any individuals who ultimately own or control the business
- Supporting documentation, including government identification, for the business and individuals associated with the business

The information that you add to your business entity in your Shopify admin must match your legal documentation and identification exactly. For example, if your supporting documentation lists your business name as "Example123 Limited", then enter Example123 Limited in the form.

You can search through your list of business entities, as well as sort them by name or country. 

#### Add a business entity

You can add a new business entity from the Settings > Organization page of your Shopify admin. You need to include the country that your business is operating from, and how the business is registered.

The information that you need to add to your business entity depends on the following factors:

- The country that your business is operating from
- Whether you're selling as an individual or have a registered business
- If your business is registered, then the type of business that you're operating

After you create a business entity, you can edit the business entity to add additional details, such as persons and required documentation for your business type.

Steps:

- From your Shopify admin, go to Settings > Organization.
- In the Business entities section, click Add.


## Adding a Business Entity

- In the Business details section, select the country that your business is operating from from the drop-down menu.
- Select the Individual business registration type.
- In the Person section, fill out your name and address.
- Click Save.
- Optional: You can edit your business entity to add additional business details, such as a nickname, or personal details, such as uploading government identification.

From your Shopify admin, go to Settings > Organization.

In the Business entities section, click Add.

In the Business details section, select the country that your business is operating from from the drop-down menu.

Select the Individual business registration type.

In the Person section, fill out your name and address.

Click Save.

Optional: You can edit your business entity to add additional business details, such as a nickname, or personal details, such as uploading government identification.

- From your Shopify admin, go to Settings > Organization.
- In the Business entities section, click Add.
- In the Business details section, select the country that your business is operating from from the drop-down menu.
- Select the Registered business registration type.
- Select the type of business that you're operating from the drop-down menu.
- In the Registered business name field, enter your registered business name. This name must match the business name on any legal documentation for your business.
- Optional: In the Nickname field, enter a nickname for your business. The nickname displays in your Shopify admin and is for your personal reference only.
- In the Business entity address section, enter the business address. The address must be in the same country that your business is operating from.
- Click Save.
- From the business details page, add any required people, government identifiers, and documents.

From your Shopify admin, go to Settings > Organization.

In the Business entities section, click Add.

In the Business details section, select the country that your business is operating from from the dr


# Business Entity Management

## Editing a Business Entity

You can edit the following details of an existing business entity from the details page:

- Business details such as address or nickname
- People associated with your business
- Government identifiers
- Supporting documentation

You cannot edit the type of business or the country that the business is operating from. If your business has changed (for example, from a sole proprietorship to a private corporation), add a new business instead, and then set the new business entity on any stores that you want to update.

### Steps:

- From your Shopify admin, go to Settings > Organization.
- In the Business entities section, click the name of the business that you want to edit.
- Update any of the following details:
- In the Business details section, click the icon, and then edit any details that you want to update.
- In the Personal details section, click the icon, and then update your personal information, or add supporting documentation in the Government identifiers and Documents sections.
- Click Save.

- From your Shopify admin, go to Settings > Organization.
- In the Business entities section, click the name of the business that you want to edit.
- Update any of the following details:





## Update Business Entity Details

To update details for a business entity, follow these steps:

- From your Shopify admin, go to Settings > Organization.
- In the Business entities section, click the name of the business you want to edit.
- Update the following details:
    - In the Business details section, click the icon and edit the desired details.
    - In the People section, manage people.
    - In the Government identifiers and Documents sections, add supporting documentation.
- Click Save.

## Archive a Business Entity

You can archive a business entity from your Organization settings. Archived entities are read-only and cannot be used for stores, markets, payments, or other Shopify services like Shopify Balance or Shopify Capital. You cannot archive an entity currently in use by stores or with a pending payout. You can unarchive an entity from the Archived view at any time.

### Steps:

- From your Shopify admin, go to Settings > Organization.
- In the Business entities section, click the name of the business you want to archive.
- Click Archive.
- In the Archive business entity dialog, click Archive.

To unarchive an archived business entity, click its name and then click Actions > Unarchive.





## Plan requirement

If your store or organization is on the Shopify Plus plan, and you have multiple payment entities, then you need to contact Shopify Plus Support to change a store's default business entity.

You can set a default business entity for a store from the Settings > General page of your Shopify admin. Before you can set a new default business entity for your store, you need to deactivate Shopify Payments. If you change to a different business entity, then you need to add the entity to your organization settings first.

If your store uses Shopify Payments, then you need to deactivate Shopify Payments before you can change your store's country in your Shopify admin. Only the store owner can deactivate Shopify Payments.

### Steps:

- From your Shopify admin, go to Settings > General.
- In the Store details section, click the icon next to Billing address.
- Click deactivate Shopify Payments.
- In the dialog, click Deactivate Shopify Payments.
- In the Business entity section, click the icon.
- In the Switch store business entity dialog, select a business entity from the drop-down menu.
- Click Confirm.
- Go to the Payments page.
- Click Activate Shopify Payments.

From your Shopify admin, go to Settings > General.

In the Store details section, click the icon next to Billing address.

Click deactivate Shopify Payments.

In the dialog, click Deactivate Shopify Payments.

In the Business entity section, click the icon.

In the Switch store business entity dialog, select a business entity from the drop-down menu.

Click Confirm.

Go to the Payments page.

Click Activate Shopify Payments.

## Manage people

If your business isn't an individual business, then add any individuals who ultimately own or control the business, including the following types of people:

- The business owner
- Account representatives, such as a senior executive with legal signing authority
- Equity owners
- Directors of the business

You can view and manage people associated with your business in 


## The People Section of the Business Details Page

If your business type is Individual business, then the People section doesn't display in your Shopify admin. You can manage your personal information from the Business details section of the details page.

### Relationship to Business Details

When you add a person to a business entity, you need to add their personal information, such as name and date of birth, contact information, and residential address. You also need to define the person's relationship to the business. You can select one or more of the following roles for each person:

- Account representative. You can only add one account representative to an entity.
- Executive
- Director
- Equity owner. If you select Equity owner, then enter the Equity percentage. The total equity percentage for all people in the entity can't exceed a total of 100 percent.

### Add a Person to a Business Entity

You can add a new person to your business entity, or you can select an existing person from another business entity in your organization.

#### Steps:

- From your Shopify admin, go to Settings > Organization.
- In the Business entities section, click the name of the business that you want to edit.
- In the People section, click Add.
- Select a person from the drop-down menu or search for a person.
- Click Save.

From your Shopify admin, go to Settings > Organization.

In the Business entities section, click the name of the business that you want to edit.

In the People section, click Add.

Select a person from the drop-down menu or search for a person.

Click Save.

- From your Shopify admin, go to Settings > Organization.
- In the Business entities section, click the name of the business that you want to edit.
- In the People section, click Add.
- Click Add new person
- Fill out the details for the person.
- Click Save.
- From the person's details page, add any required government identifiers and documents.

From your Shopify admin, go to Settings > Organization.

In the Business entities section, click the business that you want to edit.





## Edit a person's details

You can manage a person's contact information, relationship to your company, and update supporting documentation from the person's details page.

If your business type is Individual, then the People section doesn't display in your Shopify admin. You can manage your personal information from the business entity details page instead.

##### Steps:

- From your Shopify admin, go to Settings > Organization.
- In the Business entities section, click the name of the business that you want to edit.
- In the People section, click the name of the person that you want to edit.
- Edit any details that you want to change.
- Click Save.

From your Shopify admin, go to Settings > Organization.

In the Business entities section, click the name of the business that you want to edit.

In the People section, click the name of the person that you want to edit.

Edit any details that you want to change.

Click Save.

## Remove a person

If a person no longer has control of your business, then you can remove them from the business entity.

##### Steps:

- From your Shopify admin, go to Settings > Organization.
- In the Business entities section, click the name of the business that you want to edit.
- In the People section, click the name of the person that you want to remove.
- Click Actions > Remove.
- In the dialog, click Delete to confirm.

From your Shopify admin, go to Settings > Organization.

In the Business entities section, click the name of the business that you want to edit.

In the People section, click the name of the person that you want to remove.

Click Actions > Remove.

In the dialog, click Delete to confirm.

Government identification might be required for both your business and for people in your business.


# Government Identification

The identification needed, and accepted types of identification depends on the country where your store is based and your business type. Learn more about general requirements and country-specific information requirements for Shopify payments.

After you select a country and government identifier type, the identification number field in your Shopify admin displays the number that you need to enter.

## Add Government Identification

After you enter the identification number, the number is hidden by default. Only eligible users can view the number.

### Steps:

- From your Shopify admin, go to Settings > Organization.
- In the Business entities section, click the name of the business that you want to manage.
- Optional: If the government identification is for a person, then click the name of the person.
- In the Government identifications section, click Add government identification.
- Verify your identity.
- In the Add government identification dialog, add the following information:
  - Select a country or region.
  - Select an identification type.
  - Enter the identification number that matches the required number of digits displayed.
- Click Add identifier.

From your Shopify admin, go to Settings > Organization.

In the Business entities section, click the name of the business that you want to manage.

Optional: If the government identification is for a person, then click the name of the person.

In the Government identifications section, click Add government identification.

Verify your identity.

In the Add government identification dialog, add the following information:

Select a country or region.

Select an identification type.

Enter the identification number that matches the required number of digits displayed.

Click Add identifier.

## Edit Government Identification

You can update existing government identification for your business entity or for people in the entity, such as an identification number.

### Steps:

- From your Shopify admin, go to Settings > Organization.
-


## Manage documents

Documentation is required for both your business and for people in your business. The documentation needed, and accepted documentation depends on the country where your business is operating from and your business type. Learn more about general and country-specific information requirements for Shopify payments.

After you upload a document, you can't edit it. If you need to replace a document, then you need to delete the document, and then add a new document of the same type to replace it.

### Delete government identification

You can delete government identification that's no longer required for your business entity or person.

#### Steps:

- From your Shopify admin, go to Settings > Organization.
- In the Business entities section, click the name of the business that you want to manage.
- Optional: If the government identification is for a person, then click the name of the person.
- In the Government identifications section, click Delete.
- In the dialog, click Delete.

In the Business entities section, click the name of the business that you want to manage.
Optional: If the government identification is for a person, then click the name of the person.
In the Government identifications section, click>.
In the dialog, edit or update the details.
Click Save identifier.

- Optional: If the government identification is for a person, then click the name of the person.
- In the Government identifications section, click>.
- In the dialog, edit or update the details.
- Click Save identifier.





```markdown
# Document Upload and Management

Some types of documentation, such as a driver's license, have both a front and back side. After you select the type of document, you'll be prompted to upload either one document, or both a front and back document.

To view documents that you've uploaded, go to the Documents section on the details page of the entity or person. To review the document file, click the file link.

## Adding a Document

Here are the steps to add a document:

- From your Shopify admin, go to Settings > Organization.
- In the Business entities section, click the name of the business that you want to manage.
- If the government identification is for a person, click the name of the person.
- In the Documents section, click Add document.
- In the Add document dialog, select the type of document that you want to add from the drop-down menu.
- Click Add file, and then select a document from your device.
- You can edit the name of the document.
- Click Done.

## Deleting a Document

You can delete a document that's no longer required for your business entity or person, or that you've replaced with updated documentation.

Here are the steps to delete a document:

- From your Shopify admin, go to Settings > Organization.
- In the Business entities section, click the name of the business that you want to manage.
- If the government identification is for a person, click the name of the person.
- In the Documents section, click Delete.
- In the dialog, click Delete.
```

# View government identification and documentation details

##### Caution

Government identifiers and documentation are sensitive information. Only assign permissions to view this information to your most trusted users.

The identification number is hidden by default. Eligible users can reveal the identification number temporarily.

After you navigate away from the page, close your browser tab, or close the Shopify app, the identification number reverts to hidden.

Each time that a user reveals sensitive information related to your business entity, the action is logged in the User management activity log on the Users > Security page of your Shopify admin settings. Learn more about the User management activity log.

##### Steps:

- From your Shopify admin, go to Settings > Organization.
- In the Business entities section, click the name of the business that you want to manage.
- Optional: If the government identification is for a person, then click the name of the person.
- View information for either of the following details:

From your Shopify admin, go to Settings > Organization.

In the Business entities section, click the name of the business that you want to manage.

Optional: If the government identification is for a person, then click the name of the person.

View information for either of the following details:

- In the Government identifications section, review the region and name. Click to reveal the identification number.
- In the Documents section, click the file link next to the document that you want to view.

- Follow the suggested verification method to verify your account.

## How to Contact Shopify Support

*Source: https://help.shopify.com/en/manual/your-account/contact-shopify-support*

## How to Contact Shopify Support

Shopify provides various support o





# Support for the Shop app

Support for the Shop app is divided between customers who use the app to shop, and merchants who use the Shop app as a sales channel.

- Customer-facing support: The Shop app support team helps customers using the app for shopping, order tracking, and payment options. Shop app users can visit the Shop Help Center to learn how to contact a store or shipping carrier, or report an issue using the Shop app.
- Merchant-facing support: If you're a merchant with questions about the Shop channel, then you must contact Shopify Support directly. Merchant-specific issues aren't handled by Shop app support.

### Getting help with apps

Most apps in the Shopify App Store are built by third-party developers, and support varies depending on who created the app.

Shopify only provides support for Apps by Shopify. For apps or sales channels built by third-party developers, you need to contact the developer directly.

For detailed information about getting support for apps, visit Getting support for your apps.

### Getting help with code questions

Shopify.dev is the best place to find code solutions. You can also ask the .dev assistant. Click the search bar, and then click Open Assistant and ask your questions about code. Shopify Community is also a great place to ask questions and get help from developers on the forums. Unless you're on the Shopify Plus plan or a Shopify Partner, Shopify Support can't help with most custom code issues.

### Support for free themes from Shopify

Shopify provides support for free themes developed by Shopify, including basic troubleshooting, admin management, and guidance on certain business topics such as marketing. Coding modifications are outside Shopify Support’s scope.

If you use a free Shopify theme and are on the Basic plan or higher, then you get up to 60 minutes of free design s


# Support for Shopify Themes

For small theme changes, support is provided in 15-minute increments.

### Support for paid third-party themes

For paid third-party themes, support is provided by the theme developer, not Shopify Support. You can access theme documentation and contact developer support through your Shopify admin.

Third-party developers typically don’t offer customizations. For help customizing a paid theme, you can hire a Shopify Partner. Review the full details about theme support, eligibility, and the Shopify Design Policy.

### Contacting Shopify Support

Shopify offers different levels of support depending on your plan type and specific needs.

#### Shopify Support options by plan type

Your support options depend on your Shopify plan:

- For all plans: Chat (available 24/7)
- For Shopify Plus plans only: Phone support, email support, chat
- For Retail: Phone support, email support, and chat

#### Getting started with Shopify Support

The fastest way to get help is to start with our AI-powered search before reaching out to a human advisor.

Step 1: Use AI Search

Visit the Shopify Help Center and use the AI Search bar to ask your question. Available 24/7, AI Search can help in the following ways:

- Direct you to relevant help articles
- Provide easy-to-follow, step-by-step instructions

Step 2: Ask specific questions

Ask detailed questions to AI Search about your issue. Often, the suggested resources and articles will contain everything you need to resolve your problem without waiting for a Support Advisor.

#### Connect with a human support advisor

If AI Search doesn’t resolve your issue, then you can connect with a Shopify Support advisor.

##### Steps:

- Go to help.shopify.com.
- Click the Chat with us button located at the bottom-right corner of the page to connect with a Shopify Support advisor.
- Log in if prompted. Click Log in to access your account. If you can’t log in or are new to Shopify, then click I can't access my account or New to Shopify? Get Started. Alternatively, if you can’t log in.





# Shopify Support

## Connecting with Shopify Support

To log in, then you can complete the Can't log in form at [https://help.shopify.com/en/contact/login-issue](https://help.shopify.com/en/contact/login-issue).

- Complete the login process using your email and password or alternative methods such as passkeys, Facebook, or Google. You might need to enter a verification code sent to your phone.
- Select your active store.
- After logging in, the Help Center chat will open, placing you in the support queue with the estimated wait time displayed.

**Note:** You must be logged into your store to connect with a Shopify Support advisor. If you submitted the Can't log in form, then a Support Inbox ticket won't be created on your behalf. Support Inbox tickets are generated only after live chat sessions with advisors.

## Maximizing your Shopify Support experience

These tips help you get faster, more effective assistance from Shopify Support:

- Share screenshots: Help support advisors understand your issue quickly by sharing relevant screenshots. Click the Paperclip icon in the chat to attach files.
- Be specific: Describe your issue in detail, including what you were trying to do and what happened instead.
- Have your store information ready: Make sure you know which store you need help with.

## Shopify Support limitations and availability

Understanding the following limitations helps set proper expectations for your support experience:

- No phone support for non-Plus plans or non-Retail: Unfortunately, you can't request a callback or phone Shopify directly if you're on a Basic, Grow, or Advanced plan.
- No email support for non-Plus plans or non-Retail: For stores on non-Shopify Plus plans or non-Retail, AI Search is the default support experience and only way to connect with a Support Advisor.
- 24/7 availability: AI Search is available around the clock, every day of the year.
- Leave the queue: If you no longer need support while waiting, then you can click Leave queue to exit.

## Enhanced Shopify Plus Support options

If your store is on the Shopify Plus plan, then you have


# Support Options and Account Language

The following additional support options are available through the Help Center:

- Chat with Plus Support: Chat with Plus Support Advisors through the Help Center chat
- Phone support: Direct phone line to Plus Support Advisors
- Email support: Submit tickets by email, with typical response times of 48 hours

## Enhanced Retail Support options

If your store is on Retail, you have the following additional support options available through the Help Center:

- Phone support: Direct phone line to Retail Support Advisors
- Email support: Submit tickets by email, with typical response times of 48 hours

## Choosing your account language and region

*Source: https://help.shopify.com/en/manual/your-account/languages*

The Shopify admin can be displayed in multiple different languages. You can also change the format of the time, date, currency, and numbers in your Shopify admin by changing the region of your account. You can change your account language and region at any time.

### Available languages

The Shopify admin can be changed to the following languages:

- Chinese (Simplified)
- Chinese (Traditional)
- Czech
- Danish
- Dutch
- English
- Finnish
- French
- German
- Italian
- Japanese
- Korean
- Norwegian (Bokmål)
- Polish
- Portuguese (Brazil)
- Portuguese (Portugal)
- Spanish
- Swedish
- Thai
- Turkish

### Changes to Vietnamese language support

As of September 11, 2024, Shopify has discontinued Vietnamese translations on all merchant-facing surfaces, including the Shopify admin, Shopify.com, and help.shopify.com. The default language for the Shopify admin interface has been switched to English. This change doesn't impact customer-facing elements such as your checkout, cookie banner, privacy policy, data sales opt-out page, and default content for themes built by Shopify, which continue to support Vietnamese.

You can select an alternative language for your Shopify admin in your account settings.





## Change your account language

Changing your account language changes only the language that is displayed to you in your Shopify admin. It won't affect the language of your online storefront. To change the language of your online storefront, refer to Translating themes.

**Note:** The language that is used in your Shopify app is determined by your device's language settings. Learn more about changing the Shopify app language.

**Steps:**

- From your Shopify admin, click your store name in the top bar.
- Click your profile.
- In the Preferred languages section, click the Language drop-down menu, and then select a language from the list.
- Click Save.

From your Shopify admin, click your store name in the top bar.

Click your profile.

In the Preferred languages section, click the Language drop-down menu, and then select a language from the list.

Click Save.

## Change your account region

Changing your account region adjusts the numbers, currencies, time, and date in your Shopify admin to match the standard formatting of the region that you choose.

**Steps:**

- From your Shopify admin, click your store name in the top bar.
- Click your profile.
- In the Preferred languages section, click Change regional format.
- In the Regional format dialog, click the Region drop-down menu, and then select a region from the list.
- Click Done.
- Click Save.

From your Shopify admin, click your store name in the top bar.

Click your profile.

In the Preferred languages section, click Change regional format.

In the Regional format dialog, click the Region drop-down menu, and then select a region from the list.

Click Done.

Click Save.

Review the following examples using $ USD for the numbers, currencies, time, and date formats of each language and region. You might have shortened versions of these formats in your Shopify admin, depending on the information that's being displayed.

## Reporting admin


# Language Issues

If you notice any language issues in the Shopify admin, then you can report them by using a dedicated language feedback form.

## Activate the language feedback form

To submit language feedback, you need to activate the feedback form in your Shopify account settings.

After you activate the feedback form, you can click the icon to close the feedback form until your next session. You can also deactivate the feedback form from your Shopify account.

### Steps:

- From your Shopify admin, click your store name in the top bar.
- Click your profile.
- In the Preferred languages section, select Give language feedback.
- Click Save.

From your Shopify admin, click your store name in the top bar.

Click your profile.

In the Preferred languages section, select Give language feedback.

Click Save.

## Submit language feedback

If you activated the Report a language issue feedback form in your account settings, then the feedback form displays in your Shopify admin.

You can report language issues by clicking the form, and then submitting feedback in either of the following two ways:

- Click specific text in your admin to add it to the feedback form.
- Submit general feedback.

You can provide additional feedback details by entering a description of the feedback, and selecting the type of problem from the available types. You can choose from the following issue types:

- Unclear or confusing
- Formatting
- Error

### Steps:

- In your Shopify admin, click Report a language issue.
- Click the text that you want to submit feedback for.
- Optional: In the Type of problem field, select the issue type.
- Optional: In the Describe the problem field, enter a description of the problem with the selected text.
- Click Submit.

- In your Shopify admin, click Report a language issue.
- Click Give general feedback.
- Provide either or both of the following feedback details:

- In the Type of problem field, select the issue type.
- In the Describe the problem field, enter a description of the problem.


## Logging in to your Shopify account

*Source: https://help.shopify.com/en/manual/your-account/logging-in*

### Adding a domain to Shopify

*Source: https://help.shopify.com/en/manual/domains/add-a-domain*

## Identity verification on Shopify

Identity verification protects your business from impersonation, account takeovers, and fraudulent activities. This process helps Shopify comply with financial regulations and keeps your business and customers safe.

### Identity verification requirements

Identity verification helps confirm the correct person or business is involved. This includes information about who completes verification, what documents are needed, and how data is protected.

#### Who needs to complete the identity verification request

In most cases, the store owner is required to complete the identity verification request. A reverification might be requested when account details change or during periodic reviews.

An identity verification request might be sent to a specific individual outside of the store's administrators. This occurs when submitting certain forms, such as reporting a merchant, or when an individual has requested an update to the details on their account.

#### Items needed for identity verification request

To complete the identity verification process, the following items are required:

- A valid, government‑issued photo ID such as a passport, driver’s license, or national identification card.
- A selfie or short liveness check using your device’s camera.
- A device with a working camera, good lighting, and a stable internet connection.

### Complete identity verification request

Identity verification takes a few minutes but can take longer when manual review of the information is r


# Shopify Identity Verification

Required. Any requests for additional information are communicated through the Shopify admin or by email. Certain Shopify account features might be restricted until verification is complete.

## Steps:

- From your Shopify admin, click the identity verification prompt to start the verification process. Alternatively, click the secure link in the verification email.
- Review the information in the “Verify your identity” window, then click Agree and continue.
- Continue with the verification process on your mobile device or choose Other options to use another device.
- Photograph your original physical ID document. Scans, photocopies, or screen images aren't accepted. Ensure all four corners are displayed and no fingers cover any information.
- If your document has two sides, then photograph both the front and back.
- Complete the selfie or liveness check by following the on-screen instructions. Keep your face well-lit and remove hats, masks, or tinted glasses.
- After all photos are captured, the verification is automatically submitted and the request is complete.

## Document Upload Recommendations

Follow these recommendations when uploading documents:

- Use a valid, unexpired document.
- Use bright, indirect lighting to avoid glare, shadows, and reflections.
- Place the ID on a flat, contrasting background and clean the camera lens before capturing the image.
- Make sure the image is sharp, not blurry, with all edges fully displayed.
- The name on the document must exactly match the name on the Shopify account.
- The date of birth on the document must also match account details.
- For verification requests tied to a specific individual, their name will display in the first stage of the process. Ensure the documentation matches that name.
- Confirm camera permissions are activated in the browser or mobile device settings.
- Use an up-to-date version of Chrome, Safari, or Firefox. If desktop verification fails,

```markdown
## Troubleshooting IDV requests

If you can't open the verification flow, then try these troubleshooting steps:

- Sign out and back into your Shopify admin. If you're having trouble logging in, then review the troubleshooting login guide.
- Try incognito mode or another device.
- Clear your browser cache and cookies.
- Verify the browser isn't set to block all cookies.
- Try using mobile data or another internet connection.
- Verify your browser is up to date.
- Verify you aren't using a Virtual Private Network (VPN) or have a firewall activated that blocks Shopify.

If your camera can't be detected or is blocked, then try the following troubleshooting steps:

- Check and allow camera permissions in your browser settings: Most browsers display a camera icon or lock icon in the address bar. Find the camera permissions in your browser's site settings. Make sure Shopify is granted access in the camera permissions.
- Verify camera permissions in your operating system settings: Check your system's privacy or security settings. Search for camera or media permissions. Ensure your browser is allowed to access the camera.
- Close any other applications that might be using the camera.
- Refresh the verification page and try again.

If your document is continuously rejected, then try these troubleshooting steps:

- Use a different valid government ID (passports are widely accepted).
- Ensure good lighting when taking the photo.
- Remove any cases or holders from the document.
- Display the full document in the frame.
- Confirm the selected document type and country match your actual document.

If you run out of attempts or receive the error “We couldn’t verify you”, then try these troubleshooting steps:

- Wait for some time before trying again.
- Check your email for any messages about this issue.
- If the issue persists, then contact Shopify Support.

If your documents
```

## Log in and out of your Shopify account

You can access your Shopify account by entering [https://www.shopify.com/login](https://www.shopify.com/login) into your desktop web browser. Alternatively, you can log in through the Shopify app on your tablet or mobile device. You can also log in to the Shopify app using your mobile device's biometrics. The Shopify app is compatible with iOS, iPadOS, and Android operating systems.

### Log in to your Shopify account

You can log in to your Shopify admin using your internet browser on a desktop, a tablet, or a mobile device. On tablet and mobile devices, you can also log in using the Shopify app.

If you've logged in to your store on the same device before, then your store might already be listed on the login page. You can log in by selecting your store, and you aren't prompted to enter your email address.

If you want to log in to your Shopify admin on your tablet or mobile device without using the Shopify app, then you can use your internet browser and log in to your Shopify admin the same way as you log in on a desktop device.

##### Steps:

- Go to the Shopify login page.
- Enter the email address that's associated to your Shopify account or use one of the login services to log in.
- Enter your password, and then click Log in.
- If you have two-step authentication activated on your Shopify account, then enter the authentication code using your authentication method, and then click Log in.
- If you have multiple Shopify stores associated to your Shopify account, then select the store that you want to access.
- Open the Shopify app, and then tap Log in.
- Tap Continue.
- Enter the email address that's associated to your Shopify account or use one of the login services to log in.
- Enter your password.


## Log in to multiple Shopify accounts

You can log in to multiple accounts using a tablet or mobile device on the Shopify app. You can't log in to multiple accounts on a desktop device, you can only switch between different accounts.

After you log in to an account, it becomes your active account and you can switch between your accounts.

### Steps:

- From the Shopify app, tap the profile icon next to your store name.
- Tap your account.
- Tap Manage account.
- Tap your email address.
- Tap Log in to another account, then Continue.
- Tap Log in to a different account.
- Enter your email address that's associated to the Shopify account or use one of the login services to log in.
- Enter your password, and then tap Log in.
- If you have two-step authentication activated on your Shopify account, enter the authentication code using your authentication method, and then tap Log in.
- If you have multiple Shopify stores associated to your Shopify account, choose the store that you want to access.

- From the Shopify app, tap the profile icon next to your store name.
- Tap your account.
- Tap Add store.
- Tap Log in to a different account.
- Enter your email address that's associated to the Shopify account.





# Logging In and Out of Shopify

## Recover your Shopify login details

Review the following information to help you recover your login details:

- Forgot your password: If you forget your Shopify account password, then you can reset your password.
- Forgot your email address: If you forgot your email address, then try troubleshooting. If you need to update the email address that's associated with your Shopify account, then contact Shopify Support.
- Other login issues: If you're experiencing different issues when trying to log in to your account, then try following these troubleshooting steps.

## Log out of a Shopify account

- From your Shopify admin, click the store name.
- Click Log out.

- From the Shopify app, tap the profile icon next to your store name.
- Tap your account.
- At the bottom of the page, tap Log out.
- Tap Log out.

- From the Shopify app, tap the profile icon next to your store name.
- Tap your account.
- At the bottom of the page, tap Log out.
- Tap Log out.

## Using login services

You can connect your Shopify account to an external login service, such as Apple, Facebook, or Google, to quickly and securely access your Shopify account. Login services can simplify access to your account and reduce the number of passwords you need to manage.

You can also activate the option to log in with Google Workspace, which simplifies the login process for you and your staff when you regularly use Shopify and Google Workspace apps, such as Google Docs or Google Calendar.

Tip: Learn about activation.


## Connect your Shopify account to an external login service

You can connect your Shopify account to an external login service, such as Apple, Facebook, or Google, to quickly and securely access your Shopify account.

### Steps:

- From your Shopify admin, click your store name in the top bar.
- Click your profile.
- In the Login services section, click Connect to your desired social provider (Apple, Facebook, or Google).
- When prompted, sign in to the corresponding social provider to connect your account.

From your Shopify admin, click your store name in the top bar.

Click your profile.

In the Login services section, click Connect to your desired social provider (Apple, Facebook, or Google).

When prompted, sign in to the corresponding social provider to connect your account.

## Activate login services for Google Workspace

You can use login services to log in to your Shopify admin using Google Workspace. Your email address needs to be the same for both your Shopify staff and your Google Workspace account.

You need to be the store owner or a staff member with the External login services permission to activate or deactivate login services.

### Steps:

- From your Shopify admin, go to Settings > Users.
- In the Login services section, click Edit to view options for Google Apps.
- Check Enable Google Apps for login.
- Enter your Google Workspace domain name.
- Click Save.

From your Shopify admin, go to Settings > Users.

In the Login services section, click Edit to view options for Google Apps.

Check Enable Google Apps for login.

Enter your Google Workspace domain name.

Click Save.

## Add staff for Google Workspace

You need to add staff in your Shopify admin before they can log in to Shopify using Google Workspace.

### Steps:

- Add staff in your Shopify admin.
- Verify that you're logged in to your Google Workspace account. Your email address needs to be the same for both your Shopify staff and your Google Workspace account.


# Resetting passwords

You can reset your login password if you forget it, or if you want to keep your account more secure by resetting it. If you have two-step authentication activated, then you'll need to verify your account. You can also update your password at any time from your Shopify account.

Your password must be at least eight characters, and can’t begin or end with a space.

Resetting your password removes any third-party login services, such as Sign in with Google or Sign in with Apple. After you reset your password, you can add your third-party login service again.

If you forgot your Shopify POS PIN, then you can change your PIN.

## Reset your forgotten password

If you forgot your password and are logged out of your account, then you can reset your password.

# Deactivate login services for Google Workspace

You can deactivate login services for Google Workspace, which removes the option for your staff to use Google Apps to log in to Shopify.

## Steps:

- From your Shopify admin, go to Settings > Users.
- In the Login services section, click Edit to view options for Google Apps.
- Uncheck Enable Google Apps for login.
- Review the list of accounts set to lose access to your store after Google Workspace is deactivated, then confirm the list of accounts that can still log in using a Shopify email and password.
- Click Save.

From your Shopify admin, go to Settings > Users.

In the Login services section, click Edit to view options for Google Apps.

Uncheck Enable Google Apps for login.

Review the list of accounts set to lose access to your store after Google Workspace is deactivated, then confirm the list of accounts that can still log in using a Shopify email and password.

Click Save.

# Using passkeys

*Source: https://help.shopify.com/en/manual/your-account/logging-in/passkeys*

# ClickLog

Click into access your Shopify admin.

# Resetting Your Shopify Password

You'll need access to the email address on your Shopify account and any additional security measures, such as two-step-authentication, to reset your password.

## Steps:

- From the Shopify login page, enter your store address and click Next.
- Enter the email that you used to create your Shopify account, and then click Continue with email.
- Click Forgot password?.
- Enter the email that you used to create your Shopify account.
- Click Reset password.
- You are sent an email with a link to reset your password. In the email, click Reset password.
- Enter your new password in the Confirm password field.
- Click Reset password.
- Return to your Shopify login page and log in with your new password.

- Open the Shopify app, and then tap Log in.
- Enter the email that you used to create your Shopify account.
- Tap Continue with email.
- Tap Forgot password?. If you can't access the email address, then change to your secondary email address.
- Tap Email password reset.
- You are sent an email with a link to reset your password. In the email, tap Reset password.
- The password-reset screen opens in your iPhone's browser. Enter a new password.

## Caution

Each of your passwords should be unique. Don't use the same password for more than one account, even if the accounts are related.

- Enter your new password again in the Confirm password field.
- Tap Reset password.
- Return to the Shopify app and log in with your new password.

- Open the Shopify app, and then tap Log in.
- Enter the email that you used to create your Shopify account.
- Tap Continue with email.
- Tap Forgot password?. If you can't access the email address, then change to your secondary email address.
- Tap Email password reset.
- You are sent an email with a link to reset your password. In the email, tap Reset password.
- The password-reset screen opens in your Android's browser. Enter a new password.

## Caution

Each of your passwords should be unique. Don't use the same password for more than one account, even if th


## Reset your password

You can reset your password at any time from your Shopify account's Security page. If you have two-step authentication active, then you might need to perform additional verification.

### Steps:

- From your Shopify admin, click your store name in the top bar.
- Click your profile, and then click Security.
- In the Password section, tap Change your password.
- In the Change your password dialog, enter your current password, and then enter a new password, and the new password again to confirm.
- Tap Change password.

From your Shopify admin, click your store name in the top bar.

Click your profile, and then click Security.

In the Password section, tap Change your password.

In the Change your password dialog, enter your current password, and then enter a new password, and the new password again to confirm.

Tap Change password.

- From your Shopify app, tap the icon next to your store name.
- Tap your name.
- Tap Manage account. It opens in your mobile browser.
- Tap the Security tab.
- In the Password section, tap Change your password.
- In the Change your password dialog, enter your current password, and then enter a new password, and the new password again to confirm.
- Tap Change password.

- From your Shopify app, tap the icon next to your store name.
- Tap your name.
- Tap Manage account. It opens in your mobile browser.
- Tap the Security tab.
- In the Password section, tap Change your password.
- In the Change your password dialog, enter your current password, and then enter a new password, and the new password again to confirm.
- Tap Change password.

## Switching between stores

*Source: https://help.shopify.com/en/manual/your-account/logging-in/shopify-admin-dropdown*

## Switching between stores

When you have multiple Shopify stores and organizations associated with the same email address,

# Keep track of multiple stores

The store switcher contains the Shopify stores where you have an account with the same email address.

To help make your stores more secure, you and each user in your store need to verify your email address for each store. When your email is verified on a store, you can switch to other stores.

The store switcher doesn't include any stores that are frozen, paused, or closed. If you re-activate a frozen, paused, or closed store, then that store will be re-added to the list of available stores.

## Support for two-step authentication and external login services

The store switcher supports both two-step authentication and external logins using GSuite.

If you have activated these features for your store, then you can be asked for your passcode (two-step authentication) or to log in to your external service, such as GSuite, when you navigate to a store.

### Add stores to your Shopify app store list

Before you can switch stores in the Shopify app, you need to add stores to your store list.

#### Steps:

- From the Shopify app, tap.
- Tap the store name, and then tap Add or remove stores.
- Select which stores you want to add by tapping the toggle button.

Now you can use the store switcher to change between stores.

### Using the store switcher to change between stores

You can use the store switcher to navigate to stores where you have accounts with the same email address.

Before you begin, make sure that your email address is the same across your stores. You also need to verify your email address for each store.

#### Steps:

- Log into the Shopify admin of one of your stores.
- Click the name of your store.
- Select a different store to view.

- From the Shopify app, tap.
- Tap the store name and select a different store to view.

- From the Shopify app, tap.
- Tap the store name and select a different store to view.

### Switching stores in the Shopify Help Center


# Using the Chat with Us Button

To use the Chat with us button and connect with Shopify Support, you must be logged in to the correct store.

## Steps:

- Confirm that you're logged into the Shopify admin of one of your stores.
- Click the name of your store.
- Click Switch store.
- Select a store.

## Troubleshooting Common Issues

The following is a list of some common issues that can occur when you use the store switcher to navigate between your stores:

### Why is one of my stores missing?

If your store switcher dropdown list is missing a store, then check that your account in that store uses the same email address as your other stores. The store switcher uses your email address to identify the stores where you have accounts.

### Why do I keep being asked to verify my email address?

If your email address is not verified on a store, you're asked to verify it (even if you've already verified it on another one of your stores). You need to complete the verification steps for each store associated with an email address. After the email address is verified on all your stores, you can switch to other stores and won't be prompted to verify again. Learn how to verify your email address.

### Why do I always have to re-enter my password?

If you have a Shopify Plus store where you haven't verified your email address, then when you select it from the store switcher you're asked for its password. Learn how to verify your email address.

### Why can I only see 500 stores?

500 stores is the maximum amount that can be displayed in the menu. If you have more than 500 stores in your organization, then you can use the search feature to switch to a store that isn't listed.

## Setting up a Shopify ID

*Source: https://help.shopify.com/en/manual/your-account/logging-in/sso-migration-guide*

A Shopify ID (also known as single login, single sign-on, or SSO) includes your email address and a password. You use your Shopify ID to log in to all the stores, programs, and re


# Shopify ID

Shopify ID belongs to an individual user, and not to a store. Each user must create and use their own Shopify ID to access any store, Shopify Academy, the Partner Dashboard, or the Shopify Community forums.

It takes only a moment to review your stores and set up your Shopify ID. After the setup is complete, you will use this email address and password any time you log in.

## Benefits of a Shopify ID

The Shopify ID simplifies logging in, and offers the following benefits:

- You can switch between your stores faster.
- You can log in less often.
- You have only one password to remember for all Shopify products.

All staff need to set up a Shopify ID for their own individual accounts. They'll be prompted to do so when they log in.

Using a Shopify ID doesn't affect the following settings or actions:

- Access to Shopify POS. Your staff still use a PIN to log in
- Store settings or Partner Dashboard settings
- Customer accounts

## Before you start

You're prompted to set up a Shopify ID only when you use the same email address for more than one store, program, or resource. To view which email address you use for a store, check your account settings. Make sure that you use the same email address for any store, program, or resource that you want to access with the same Shopify ID. Review the following considerations:

- If you use the same email address for stores that you don't want to include in the Shopify ID, then you should use a different email address for those stores. A good way to double check this is by reviewing your list of stores in the store switcher. This is the same as the list of stores that display when you set up the Shopify ID.
- If you currently share login credentials with your staff, or if staff share login credentials with each other, then make sure that you send all staff an invitation to create their own Shopify ID. It's important for your store security that all staff have their own Shopify ID.


# Set up a Shopify ID

Otherwise, staff who have your Shopify ID login credentials will effectively have store owner permissions to all your stores that you log in to with that ID.
- If you use a password manager, then make sure that you have access to its settings so that you can update your password, if necessary.
- If you have activated two-step authentication, then make sure that you still have access to the phone number or authenticator application that you used. Authentication is required as part of the Shopify ID setup process.
- If you have an unverified email address, then you need to verify your email before you set up a Shopify ID.

You can make changes to staff in your Shopify admin at Settings > Users and permissions.

Note: After you've set up a Shopify ID, it isn't easy to go back to separate logins, or to remove a store from the Shopify ID. Make sure that before you start, you change the email addresses for the stores that you don't want to include when you set up the Shopify ID.

Steps:
- Log in to a Shopify store that shares the same email address as your other stores.
- After you log in, you're presented with a list of stores and services that are associated with that email address. Review the stores to make sure that you want to set up a Shopify ID for all the stores.
- Click Set up Shopify ID.
- Enter your current password for that store.
- If you have two-step authentication set up for some stores that are associated with this email address, then you need to authorize these stores before proceeding.
- Create a new password. This email and password combination is the one that you use to log in to all the stores that are included in the Shopify ID.
- Recommended: Set up two-step authentication for your Shopify ID. This is the best method to ensure that your store remains secure.

After you complete these steps, you use the Shopify ID to log in to your Shopify stores, programs, and resources.

Example: Fatima works at StoreCo, and 


# Shopify ID Management

When Fatima logs into StoreCo3, the prompt to set up a Shopify ID displays. After Fatima completes the process, she has one Shopify ID with a single email and password combination that she can use to access all three stores: StoreCo1, StoreCo2, and StoreCo3.

## Adding a New Store to Your Existing Shopify ID

When you create a new store by using the email address that you've already used for a Shopify ID, you can add or merge your login information for your new store.

If you want to use your existing login credentials to log in to the new store, then enter the password for your new store. If you want to use a different login for your new store, then click Remind me later to log in to your store without merging your stores. After you've logged in to your store, you can change your email address settings on the Settings > Users and permissions in your Shopify admin.

## Frequently Asked Questions

* I only have one store. Does this affect me at all?
* How do I know which stores will be accessed by a Shopify ID?
* Can I exclude stores from being accessed by a Shopify ID?
* My list is missing a store. How can I add it to a Shopify ID?
* Will my orders, products, or billing settings be combined, too?
* Will this change my staff permissions?
* What if more than one staff shares the same account?
* Can I skip this process?
* How do I log in after setting up a Shopify ID?
* If I use a password manager, then how will this affect me?
* Can I set up a Shopify ID on behalf of my staff?
* Can I require my staff to use multi-factor authentication?
* Can I remove staff from a store if the accounts are no longer active?
* Related links

### I Only Have One Store. Does This Affect Me At All?

Yes, though no action will be required on your part. If you have only one store, then a Shopify ID is created for it automatically. This means that if you add new stores and services in the future, then you can use the same Shopify ID to access them.





## Shopify ID Access and Management

#### How do I know which stores will be accessed by a Shopify ID?

The stores that display in your store switcher can be accessed by using a Shopify ID. If you haven't set up your Shopify ID yet, you will have the opportunity to review a list of stores when prompted.

#### Can I exclude stores from being accessed by a Shopify ID?

Yes. When prompted to set up a Shopify ID, you can exclude stores by clicking next to the store name. You can then change the email address for the excluded store. You can also skip stores for which you cannot complete two-step authentication.

#### My list is missing a store. How can I add it to a Shopify ID?

If a store is missing from your list, it’s likely associated with another email address. Add the missing store to your Shopify ID after setting it up for your other stores.

#### Will my orders, products, or billing settings be combined?

No. All information within your Shopify admins remains separate. Your Shopify ID only affects your login credentials, including your username, password, and two-step authentication settings.

#### Will this change my staff permissions?

No. Staff permissions remain granted on a store-by-store basis. A Shopify ID does not grant staff additional permissions. If you share your Shopify ID, others can access anything it has access to. Keep your Shopify ID private and secure.

#### What if more than one staff member shares the same account?

Before removing a shared staff account, create a separate account for each active staff member. Partners should use a collaborator account.


## Troubleshooting login

#### Can I skip this process?

No. As of March 2020, you won't be able to log in to your store until you set up your Shopify ID.

#### How do I log in after setting up a Shopify ID?

After you've set up a Shopify ID, you use the email address and the password that you chose to log in to all stores that use that email address. You can also use this email address and password to log in to other Shopify resources.

#### If I use a password manager, then how will this affect me?

As part of the Shopify ID setup process, you're prompted to choose a new password for your Shopify store. You'll need to make sure that this is updated in your password manager. In most cases, your password manager should prompt you to update your password. If the password manager that you use is managed by someone else, then you might need to speak to the person who is responsible for the password manager to have the password updated.

#### Can I set up a Shopify ID on behalf of my staff?

In most cases, no. Setting up a Shopify ID requires a user password, so typically this isn't possible. The exception to this would be if you manage the user passwords and your staff uses a password manager to log in.

#### Can I require my staff to use multi-factor authentication?

No. Staff can't be forced to use two-step authentication.

#### Can I remove staff from a store if the accounts are no longer active?

Yes. Eligible users can remove users.

### Related links

- Logging in to Shopify
- Managing your Shopify account
- Secure your account with two-step authentication

This guide helps you troubleshoot common login issues for your Shopify account. If you're staff on a store and are having trouble logging into a store or organization, then you must contact the store owner or organization owner to help you get access to the store again. Shopify Support

# Login Troubleshooting

I can only assist the store owner or organization owner with login issues.

Complete the general troubleshooting steps first, and then select the specific issue you're experiencing. If you continue to have problems after completing these steps, then contact Shopify Support.

To help ensure you have access to your account, set up one or more backup authentication methods on your account. You can use the backup methods to access your account in cases where the default method fails. You can also retrieve and save recovery codes to access your account when another method fails.

## Step 1: General Troubleshooting

If there was a recent event on the status page that's now resolved, then try the following local troubleshooting steps first to remove the error from your browser cache or cookies. These steps can also help resolve most login issues:

- Try incognito mode, another device, or the Shopify app.
- Clear your browser cache and cookies. Recent events listed on the Shopify status page can be stored in your cache and cookies, causing the issue to still occur. Clearing your cache and cookies can resolve that issue. If you're logged in to the Shopify Help Center with your Shopify account, then clearing your browser cache and cookies logs you out of your account.
- Try using mobile data or another internet connection.
- Verify your browser is up to date.
- Verify the browser isn't set to block all cookies, because some apps and websites might not display correctly without cookies.
- Verify you aren't using a Virtual Private Network (VPN) or have a firewall activated that blocks Shopify.

If you still experience the issue on other devices, browsers, or internet connections, then the issue might not be local.

## Step 2: Select the Login Issue

If you have two-step authentication activated on your store, then you might get a prompt to enter a 6-digit code. The code is then sent to the authentication method you set up. Learn more about logging in using two-step authentication.


### Steps:

- If you aren't receiving the SMS text with the code, then contact your mobile service provider to verify that your messages are getting to your mobile device.
- Verify that your mobile device time settings are accurate as mismatched time can cause authentication codes to fail.
- Restart your mobile device to help SMS texts come through.
- If you can't access the authentication method and set up a backup authentication method, then use the backup method.
- If you don't have access to any of your two-step authentication methods, then locate your recovery codes from the two-step authentication setup process. If you haven't updated the name of the file, then it's named shopify_recovery_codes.txt. These recovery codes are 12 digits instead of the 6-digit code, but work in the same way.

If you haven't logged into your account in some time, then you might be prompted to enter a 10-digit code. The 10-digit code is sent to the email associated with your account and is valid for 30 minutes.

### Steps:

- Check your email inbox for the 10-digit code.
- If the email isn't in your inbox, then review your spam or filtered email folders.
- If you're having trouble receiving the email or the code expired, then click Resend code from the login page or attempt to login again to resend the code.
- If you have more than five unsuccessful attempts, then you might be locked out of your account for 30 minutes as a security measure. Wait 30 minutes before trying again.

If you have multiple emails and forgot the specific email associated with your account or have forgotten your store URL, then you can use the Store Recovery page to find your account.

### Steps:

- Visit the Store Recovery page.
- Enter your email address, and then click Email store details.
- Check your inbox for an email with all stores and the store URLs associated with that email address.
- If the store isn't on the list, then try another email address on the Sto


# Recovery page

If you've tried every email address and still aren't finding the correct store, then proceed to Step 3 to contact Shopify Support.

If you no longer have access to your email account and you're the store owner or organization owner, then proceed to Step 3 to contact Shopify Support.

If you forgot your password for your store, then you can reset it using the password reset process. Learn more about resetting passwords.

## Steps:

- Click "Forgot password?" from the login page to reset your password.
- Check your email for a password reset link. The reset link is valid for 48 hours.
- If the reset link expired, then click "Forgot password?" again to receive another reset link.
- If the email isn't in your inbox, then review your spam or filtered email folders.
- If during this process you remember your password, then you can ignore the reset email and it won't impact your login credentials.

If you recently accessed the account with the same credentials and those credentials are no longer working, then verify that no one else has access to your account to make changes to your login credentials.

Your login credentials are your identity in the digital world and should be kept private and confidential. If you're concerned about a suspicious email or URL that you clicked before you started having login issues, then it could be phishing, vishing, or smishing.

Activating two-step authentication helps reduce the likelihood that someone who has acquired your login credentials will cause damage to your store. Learn more about account security best practices.

If you suspect your account has been compromised and you can't access your account to log in, then proceed to Step 3 to contact Shopify Support.

If you can log in but a message displays that your account is locked, or you receive a message that the login process went wrong and your shop is unavailable, then your account might be locked for account security and other reasons.

## Steps:

- Try the gene


# Troubleshooting Login Issues and Account Security

If you're having trouble resetting your password or have run out of password reset attempts, then try the following troubleshooting steps.

- Try logging in with a different browser.
- Try logging in using incognito or private browsing mode.
- Try using a different internet connection.
- If you've exceeded the number of attempts, then wait the designated time period as indicated on the reset page before trying again.

You can also try sending a password reset by entering your email in the password recovery field.

If you're still unable to reset your password after trying these steps, then wait 24 hours before attempting again, or contact Shopify Support.

## Contact Support

If you continue to have trouble logging in after completing the troubleshooting steps, then contact Shopify Support. When contacting support, include the following information:

- The specific error message you're receiving (if any)
- The troubleshooting steps you've already tried
- Whether you're the store owner or organization owner
- Whether you have access to your email account associated with the store

If you can't locate your recovery codes and don't have access to your two-factor authentication method, then contact Shopify Support.

If you aren't receiving password reset emails, then contact Shopify Support.

If you continue to have trouble logging in with an inactive account code or receiving the email with the code, then contact Shopify Support.

## Securing Your Account with Two-Step Authentication

Source: [https://help.shopify.com/en/manual/your-account/logging-in/two-step-authentication](https://help.shopify.com/en/manual/your-account/logging-in/two-step-authentication)





# Managing your Shopify account

You can manage your Shopify account by logging into your Shopify account, or from the Shopify admin of a store that's connected to your account. Your Shopify account has the following two pages:

- The General page contains settings for your account details, such as name and email, and Shopify admin preferences, such as language.
- The Security page contains account security settings. You can manage security settings, such as recovery codes and two-step authentication, on the Security page of your Shopify account. Learn more about security settings for your Shopify account.

You can perform the following actions from the General page of your Shopify account:

- Update, edit, or remove your Shopify account details in the Details section.
- Set up or manage a login service in the Login services section.
- View all of your stores connected to your Shopify account from the Stores section. Click View all stores to view all stores.
- Access additional Shopify resources, such as the Help Center, in the Programs and resources section.
- Manage your Shopify admin language preferences in the Preferred languages section.
- Update your Shopify account's timezone in the Timezones section.

## Update your Shopify account details

You can update your Shopify account details from the Details section of the General page of your Shopify account. You can upload or edit a profile photo, update your first name, last name, or email address, and add or update a phone number.

The following account details are required:

- First name
- Last name
- Email

The following account details are optional:

- Profile photo
- Phone number

The phone number and email address in your Shopify account isn't the same as the customer facing phone number or email in stores connected to your account. To edit the contact details in a Shopify store connected to your account, refer to Managing store details.


# Steps:

- From your Shopify admin, click your store name in the top bar.
- Click your profile.
- In the Details section, update any of the following details:

From your Shopify admin, click your store name in the top bar.

Click your profile.

In the Details section, update any of the following details:

- To add or replace your profile picture, click Upload photo.
- To update your first name, last name, or both, enter a new name in the appropriate field. Your first and last name should match your government-issued ID.

- Click Save.

- From the Shopify app, tap your store icon.
- Tap your username and email address.
- Tap Manage account.
- In the Details section, update any of the following details:

- To add or replace your profile picture, tap Upload photo.
- To update your first name, last name, or both, enter a new name in the appropriate field. Your first and last name should match your government-issued ID.

- Tap Save.

- From the Shopify app, tap your store icon.
- Tap your username and email address.
- Tap Manage account.
- In the Details section, update any of the following details:

- To add or replace your profile picture, tap Upload photo.
- To update your first name, last name, or both, enter a new name in the appropriate field. Your first and last name should match your government-issued ID.

- Tap ✓.

#### Update your email address

Your account email address is the email address that you used to sign up for Shopify. Use this email address to log in to your Shopify account.

If you're the store owner, or have a role with the store View billing and receive billing emails, then this is the email address that you use to log in to the Shopify admin. This email address is used to contact you about your Shopify account, and is separate from the store email address that your customers use to contact you.

Bills are emailed to the Shopify account email of the store owner, organization owner and to any users who have the store View billing and receive billing emails permission.


# Updating Your Shopify Account Email and Phone Number

To change the email address that you use to log in to your Shopify admin or to receive bills, you need to update your Shopify account email. Your email address is updated for all the stores that are linked to your Shopify account.

## Steps to Update Email Address

- From your Shopify admin, click your store name in the top bar.
- Click your profile.
- In the Details section next to your email address, click Update.
- In the Verify your password dialog, enter your current password and then click Next.
- In the New email field, enter your new email address.
- Click Change email.

These steps are also applicable from the Shopify app:

- From the Shopify app, tap your store icon.
- Tap your username and email address.
- Tap Manage account.
- In the Details section next to your email address, tap Update.
- In the Verify your password dialog, enter your current password and then tap Next.
- In the New email field, enter your new email address.
- Tap Change email.

## Adding, Editing, or Removing a Phone Number

You can add an optional phone number to your Shopify account.

- To add a phone number, click Add. Select your country code, and then enter your phone number.
- To update your phone number, click Update.
- To remove the phone number, click Remove.

These steps are also applicable from your Shopify admin:

- From your Shopify admin, click your store name in the top bar.
- Click your profile.
- In the Details section next to the phone number field, perform the desired action.


## Updating Your Timezone and Phone Number

From your Shopify admin, click your store name in the top bar.

Click your profile.

In the Details section next to the phone number field, you can:

- To add a phone number: Click Add. In the Add phone number dialog, select your country code, and then enter your phone number. Click Add.
- To update a phone number: Click Update. In the Update phone number dialog, select your country code, and then enter your phone number. Click Update.
- To remove a phone number: Click Remove. In the Remove phone number dialog, click Remove.

Click Save.

From the Shopify app, tap your store icon.
Tap your username and email address.
Tap Manage account.
In the Details section next to the phone number field, you can:

- To add a phone number: Tap Add. In the Add phone number dialog, select your country code, and then enter your phone number. Tap Add.
- To update a phone number: Tap Update. In the Update phone number dialog, select your country code, and then enter your phone number. Tap Update.
- To remove a phone number: Tap Remove. In the Remove phone number dialog, tap Remove.

Tap Save.

You can update your timezone in the Timezone section. This timezone setting applies to your Shopify account.

To set the timezone for a store that's connected to your Shopify account, go to the Settings > General page in the store's Shopify admin. Learn more about updating your store's timezone.


## Managing your Shopify billing

From your Shopify admin, click your store name in the top bar.
Click your profile.
In the Timezonesection, select a timezone from the drop-down menu.
Click Save.

From the Shopify app, tap your store icon.
Tap your username and email address.
Tap Manage account.
In the Timezonesection, select a timezone from the drop-down menu.
Tap Save.

From the Shopify app, tap your store icon.
Tap your username and email address.
Tap Manage account.
In the Timezonesection, select a timezone from the drop-down menu.
Tap ✓.

## Understanding billing implications before pausing or deactivating your Shopify store

If you're thinking about pausing or completely deactivating your Shopify store at the end of your current billing cycle, then it's important to understand the billing implications involved. These considerations help you transition smoothly and manage the financial risks linked to altering the status of your store.

After your store is d

# What happens when you deactivate your Shopify store

If you're the store owner and your store is eligible for deactivation, then you can cancel your subscription and your store automatically deactivates at the end of your current billing cycle through your Shopify admin.

Deactivating your store will automatically cancel your current Shopify subscription at the end of your current billing cycle. This means that if you choose to cancel your Shopify plan today and your billing cycle ends on November 25, then your store will be deactivated on November 25.

If your store is on the Plus plan, then contact a Merchant Success Specialist to proceed with the cancellation.

## What happens to your credits if you deactivate your store

If you deactivate your store, then any credits on your account remain available for 60 days. During this period, you can choose to reopen your store and use your credits. After 60 days, any unused credits will expire and be removed from your account.

### Handling post-deactivation invoices

After deactivating your store, you might still receive invoices for the following reasons:

- Third-party charges: Charges from third-party services such as apps or domains that are billed externally.
- Chargebacks: Possible chargebacks from past transactions.
- Other Shopify stores: Charges from another Shopify store that you might own. Learn how to investigate unknown charges.

### Handling pending Shopify Payments payouts after store deactivation

Even if you deactivate your Shopify store, any pending payments from Shopify Payments will continue to be processed. These funds will be sent to the bank account on file according to your selected payout schedule.

Should these payouts fail for any reason after 


## Handling chargebacks in deactivated Shopify stores

Even after deactivating your Shopify store, chargebacks can still be filed against transactions made before the deactivation.

If your store is deactivated, you lose access to your Shopify admin at the end of your current billing cycle, preventing you from submitting evidence to contest chargebacks.

To address any chargebacks effectively, you would need to reactivate your store to gain the necessary admin access to submit your defense.

## Reactivate your Shopify store

If you deactivated your store and haven't reached the end of your current billing cycle, you can reactivate your plan. If your store has been deactivated, you can reactivate your store after resolving billing issues.

### Steps:

- As the account owner or store owner, log into your Shopify admin account.
- Before you can reactivate your store, ensure that all outstanding charges are paid.
- During the reactivation process, choose a Shopify plan suitable for your business needs.
- Add or update your payment method to continue with the reactivation of your store.

## Reactivating your store during an ongoing billing cycle

If you reactivate your store in the middle of a billing cycle that hasn't ended yet, you won't be charged again for reactivating. This applies to both monthly and annual subscription plans. You've already paid for the billing cycle up to a specific date, so you won't be billed again until your next regular billing date.

For example, if you cancel your store and then reactivate it within 30 days of your most recent bill, you won't be billed again until your next scheduled billing date. If you're on an annual plan and reactivate d


# Reviewing outstanding balances before deactivating your Shopify store

It's important to review any outstanding balances, including transaction fees, shipping label charges, or app subscriptions, before your store deactivates at the end of your current billing cycle. This step prevents unexpected charges in the future.

For a detailed view of your current financial obligations, check your current Shopify bill. When using the Shopify app, the total outstanding balance displays before cancelation.

If no outstanding charges are found, then no final invoice is issued upon deactivation.

## Managing third-party app subscriptions when deactivating or pausing your Shopify store

Deactivating or pausing your Shopify store doesn't automatically cancel any third-party app subscriptions that use your payment information. These apps will continue to bill you unless you take action.

To avoid ongoing charges from these third-party services after store deactivation or pausing, you need to manually cancel each subscription. Ensure that you follow the specific cancelation procedures advised by each app provider.

For guidance on how to uninstall apps from your Shopify store, which might be necessary before canceling some subscriptions, visit uninstalling apps.

Learn more about deactivating a store with pending app charges.

## Effect of store deactivation or pausing on Shopify financial products

If you're using any Shopify financial products such as Shopify Balance, Shopify Capital, or Shopify Credit, then deactivating or pausing your store will impact your ability to access and use these products.

You might lose access to these financial tools while your store is paused or deactivated. Usability of these financial services might also be restricted or unavailable during this period.


# Managing billing on Shopify's Pause and Build plan

The Pause and Build plan allows you to temporarily pause your store operations while maintaining an active storefront. However, the sales function is deactivated, which means customers cannot complete purchases during this period.

You pay a reduced monthly fee under this plan, making it a cost-effective option if you're not fully operating your store. When deciding to resume full operations, you will need to select a new Shopify plan because the previous subscription agreement will no longer be applicable.

When your store is on the Pause and Build plan, third-party apps that were active prior to pausing your store might continue to incur charges. To prevent unwanted charges, it's important to review and possibly cancel individual third-party app subscriptions that you don't need during the pause period.

## Export your billing and payout histories

You can export your billing history directly from the Shopify admin. This action allows you to save and review all bill-related transactions associated with your account.

If you use Shopify Payments, then you can export your payout history and transaction details for your records.

## Managing domains when deactivating your Shopify store

If you have a third-party domain linked to your Shopify store, and you'll no longer be using the domain, then visit your domain provider's website and manually turn off the auto-renewal feature. This prevents the domain from being automatically renewed and billed to you after deactivating your store.

If you purchased your domain through Shopify, and you want to maintain ownership of the domain, then you should transfer it to a third-party domain provider.

## Managing gift cards and advanced purchase options in deactivated Shopify stores

Continuing obligations might exist for gift cards sold before deactivating your store. To manage outstanding gift cards, export the gift card CSV file from your Shopify admin. This file provides all nece





## Erasing personal data from a deactivated store

If you choose to deactivate your store, then your store's information is guaranteed for 2 years, in case you decide to re-open your store. However, you can request the deletion of the personal data of your customers from your deactivated store before that timeframe.

Review the following considerations before requesting that your data be deleted:

- Data can only be deleted from a deactivated store.
- Deleting data applies to only the store you request to be deleted. If you have other active or inactive Shopify stores, then data in those stores isn't deleted.
- After data is deleted, it isn't recoverable and the store can't be re-opened.
- Only the store owner can request the deletion of a store's data. No other staff member can submit the request on the store owner's behalf.

To submit your request to delete your store's personal data, contact Shopify Support. Data is deleted within 14 days after a request is completed.

Note: If you change your mind about deleting the data, then you must contact Shopify Support again before 14 days has passed to stop the data deletion process. After 14 days, your store's data is deleted and isn't recoverable.

## Navigating Shopify billing extensions and payment policies

Shopify doesn't grant extensions or grace periods for bill payments. Ensure that your billing information and payment methods are up-to-date to avoid service disruptions.

Refer to the Shopify Terms of Service for more details on payment of fees and taxes.


# Handling Payment Issues on Shopify

Shopify doesn't extend or reset free trials or promotional pricing. When using Shopify during a free trial or promotional pricing period, fees for any added apps still apply.

After your trial or promotional period ends, you need to choose a paid plan to continue using Shopify's services. If you decide not to continue with your store, cancel your subscription and any app-related charges before the next billing cycle to avoid unexpected charges.

## Handling of Payment Failures

If a payment can't be processed using an authorized payment method, Shopify attempts to process the payment again using any of your authorized payment methods. Failure to process payment within 28 days from the first attempt might lead to your store being frozen and services suspended. Your account will be reactivated upon payment of any outstanding fees, plus the fees for the next billing cycle. Refer to the Shopify Terms of Service for more details on payment of fees and taxes.

## Preventing Disruptions

It's important to keep your payment methods up-to-date and ensure sufficient funds are available. Additionally, monitoring your billing date and setting reminders can help prevent unexpected disruptions.

## Addressing Billing Discrepancies

Review invoices and raise any issues regarding the billed subscription fees. Contact Shopify Support immediately if you notice discrepancies or have any billing concerns.

## Refund Eligibility

Shopify's Terms of Service don't allow for refunds. However, if there is a proven error, you can discuss this with Shopify Support immediately to review and address the specific issue with your bill.

## Consequences of Unpaid Fees

You can't access your account or storefront during the period of suspension caused by unpaid fees.


## Reactivating an account due to non-payment

To reactivate your suspended account, you must clear any outstanding fees and also pay for the upcoming billing cycle. Access to your account and storefront will be restored upon settling these payments and updating your payment information. If you're still having difficulties accessing your online store, then you can contact Shopify Support. Refer to the Shopify Terms of Service for more details on payment of fees and taxes.

### Troubleshooting billing issues after payment

If you've paid your bill but are still experiencing issues with your online store, then consider the following information:

- Payment processing delay: It might take some time for payments to process and for your store to reactivate.
- Local troubleshooting: The issue might be local to your device or connection. Check your browser settings, internet connection, or try accessing your store from a different device. Refer to the local troubleshooting steps for guidance.

For detailed payment method troubleshooting, refer to Available payment methods for your Shopify bills.

### Reactivate your store

After you resolve billing issues, you can reactivate your Shopify store. If you had payment issues and your account was frozen, then you can unfreeze your account.

#### Steps:

- Log in: Log in to your Shopify admin as the account owner or store owner.
- Clear outstanding charges: Ensure that all unpaid charges and the next billing cycle fees are paid before proceeding with reactivation.
- Choose a plan: Select a suitable Shopify subscription plan during the reactivation process.
- Update payment information: Add or update your payment method to complete the reactivation of your store.

If you're still having difficulties accessing you


## Managing your Shopify bills

## Upcoming and past Shopify bills

The information in your upcoming and past bills can help you understand your Shopify billing and manage your finances effectively. You can view any charges that are included in your upcoming bills. This can include charges that are triggered by your billing threshold. You can also review the billing history of your Shopify account.

### View your upcoming Shopify bill

An upcoming bill in your Shopify admin contains the following details:

- The date range of the Current billing cycle
- The Running total amount of the bill
- The payment method that you use to pay your Shopify bills
- The amount that's left until you reach your billing threshold
- A breakdown of the specific charges within the billing cycle

From your Shopify admin, go to Settings > Billing.
In the Current billing cycle section, click View current charges.

From your Shopify admin, go to Settings > Billing.

In the Current billing cycle section, click View current charges.

### View your past Shopify bills

In the Past bills section, you get an overview of your previous Shopify bills. You can use the Search and filter button to search for specific bill numbers.

A past bill in your Shopify admin contains the following details:

- The 9-digit bill number, beginning with #, which also displays on your banking statement
- The payment status of the bill
- The date that the bill was issued on
- The total amount of the bill
- The payment timeline for the bill
- A breakdown of the specific charges within the bill

From your Shopify admin, go to Settings > Billing.
In 





## Paying your Shopify bills

*Source: https://help.shopify.com/en/manual/your-account/manage-billing/paying-your-bills*

### Paying Shopify bills in your local currency

*Source: https://help.shopify.com/en/manual/your-account/manage-billing/paying-your-bills/managing-payments/local-currency*

For accounting reasons, most Shopify bills are charged in US dollars, but merchants in some supported countries can be charged in their local currency. When your bills are issued in your local currency, it can reduce the amount that you pay in currency exchange fees. You can also predict some recurring expenses, such as your Shopify subscription cost, more easily because it's priced at a set cost in your local currency.

Local currency billing isn't available to stores that are on the Plus plan. If your store is on the Plus plan, then your bills, billing preferences, and payment methods are managed in Organization settings.

### Supported countries and regions for local currency billing

Local currency billing is available for merchants located in the following countries and regions:

- Australia (AUD)
- Canada (CAD)
- European Union countries (EUR)
- India (INR)
- Japan (JPY)
- Singapore (SGD)
- United Kingdom (GBP)

Billing in EUR is also available in Liechtenstein and Switzerland.

For all other countries and regions, Shopify bills are issued in USD.

In Australia (AUD) and Japan (JPY), you can use only a supported credit card for local currency billing. To use PayPal to pay your Shopify bills in Australia or Japan, you need to set your billing currency to USD.

### Change your billing currency

If you're located in an eligible country or region, then you can change your billing currency. 





# Managing Billing Currency

Changes to your billing currency are applied on your next billing cycle. Any outstanding charges are billed in your original currency and any remaining credits are converted to your new currency.

**Note**

Changes to and from INR currency in India are restricted until any outstanding invoices are settled. Before you change to INR, ensure that your store's billing address and payment method meet the guidelines for account billing for India.

**Steps**

- From your Shopify admin, go to Settings > Billing.
- Click Billing profile.
- In the Address and currency > Currency section, click Manage.
- In the Change currency dialog, select your new billing currency.
- Click Confirm.

From your Shopify admin, go to Settings > Billing.

Click Billing profile.

In the Address and currency > Currency section, click Manage.

In the Change currency dialog, select your new billing currency.

Click Confirm.

## Determining which billing charges are converted to your local currency

After local currency billing is activated for your store, all the bills that you receive from Shopify are issued in that currency. Some of the charges are converted from USD to your local currency, and others are issued at a set price in your local currency.

### Charges without conversion fees

Shopify plan subscription charges are priced directly in your local currency and aren't converted from USD.

### Charges with conversion fees

The following charges are issued in your local currency after they're converted from USD:

- App charges (one-time fees, usage fees, and subscription fees)
- Shopify POS subscriptions
- Theme purchases
- Domain purchases
- Shipping label purchases
- Third-party transaction fees

The conversion rates that Shopify applies to each charge are based on up-to-date currency exchange rates and include a 1.5% currency exchange fee, except for third-party transaction fees which are exempt. You can view the conversion rates for each charge on the bills in your Shopify admin.


```markdown
## Managing payment methods for your Shopify bills

This page provides instructions on how to manage the payment methods that you use to pay the bills on your Shopify account. You can also add a backup payment method, and change your billing address.

### Add a payment method

If you didn't select a Shopify subscription plan and add a payment method when you first created your Shopify store, then you can add a new payment method with the following steps. Depending on your location, you might be able to add more than one payment method for your Shopify billing account.

- From your Shopify admin, go to Settings > Billing.
- Click Billing profile.
- Click Add payment method.
- Set up your payment method by following the steps for the payment method that's available to you. Alternatively, select the payment method from the Payment method type drop-down menu and follow the setup instructions.

### Update or change a card payment method

You can change your payment card or update your existing payment card's information at any time in your Shopify admin. 

- From your Shopify admin, go to Settings > Billing.
- Click Billing profile.
- In the Payment methods section, click … > Replace for the payment card that you want to update or change.
- Enter the required information in the Replace credit card dialog.
- Click Replace credit card.
```

# Adding a backup payment method

If you have multiple payment methods set up in your Shopify admin, then a backup payment method is automatically set for you. The backup payment method is used when your main payment method doesn't work.

## Managing your primary and backup payment methods

If you have three or more payment methods set up in your Shopify admin, then you can choose which one to use as your main payment method and which one to use as a backup payment method. The following are examples of what you could do to manage your payment methods in your store's Billing profile:

- Set a primary payment method: Click … > Make primary to set a payment method as your new primary payment method.
- Remove a payment method: Click … > Delete to remove any payment methods that you no longer want to use.
- Add a payment method: If it's available as an option, click Add payment method to add a new payment method on your account.

If you have only two payment methods set up in your Shopify admin, then you can switch between them. When you switch your backup payment method to be the new primary payment method, the previous primary method automatically becomes your backup method.

## Incompatibility considerations for backup payment methods

If you meet one or more of the following conditions, then you can't add a backup payment method. Review the following considerations:

- Your store is on the Plus plan.
- You make manual payments.
- You have only one other payment method, which is your Shopify Balance card.

# Delete an additional payment method

To delete a payment method, you need to have another payment method on file, such as a credit card or PayPal account. If you have only one payment method on file, then you can't delete it.

### Steps:

- From your Shopify admin, go to Settings > Billing.
- Click Billing profile.
- In the Payment methods section, click … > Delete for the payment method.


## Understanding Shopify's refund policy for plans

Shopify maintains a strict no-refund policy for Shopify plans as stated in section 5.10 of the Shopify Terms of Service. This applies universally across various circumstances including plan cancellations and deactivations.

### Handling specific billing and refund scenarios

When dealing with plans on Shopify, you might encounter various scenarios where understanding the billing and refund policies is crucial. The following are some key situations and how to navigate them:

- Plan cancellation: If you cancel your Shopify plan, then no refunds are issued for any remaining period post-cancellation.
- Plan downgrades: Shopify plans are pre-paid. If you choose to downgrade your plan, you will not receive a refund for the unused portion of your current plan.

## Change your billing address

If you change the address that's associated with your credit card or co-branded debit card, then update your billing information.

Steps:

- From your Shopify admin, go to Settings > Billing.
- Click Billing profile.
- In the Payment methods section, click … > Replace for the credit card or co-branded debit card payment method that you want to change the billing address for.
- In the Replace credit card dialog, enter the required information, including your new billing address.
- Click Replace credit card.

From your Shopify admin, go to Settings > Billing.

Click Billing profile.

In the Payment methods section, click … > Replace for the credit card or co-branded debit card payment method that you want to change the billing address for.

In the Replace credit card dialog, enter the required information, including your new billing address.

Click Replace credit card.

## Delete a payment method

- Click Delete.

From your Shopify admin, go to Settings > Billing.

Click Billing profile.

In the Payment methods section, click … > Delete for the payment method that you want to delete.

Click Delete.



*Source: https://help.shopify.com/en/manual/your-account/manage-billing/refund-policy-subscriptions*


# Handling Billing Issues and Refunds

## Billing Errors and Unexpected Charges

- If you believe there's a billing error, contact Shopify Support for a thorough review and resolution.
- To avoid unexpected charges, cancel your plan before the next billing cycle begins.  Familiarize yourself with the process of deactivating your store.
- When contacting Shopify Support about a billing issue, have your account details, billing statements, a description of the disputed transaction, and any relevant documentation ready.

## Unused Service Claims

Downgrading your Shopify plan mid-cycle means your new plan takes effect at the end of your current billing cycle. Shopify doesn't provide refunds or credits for unused services.

## Requesting a Refund for Unauthorized or Incorrect Charges

For information on resolving unrecognized charges or billing discrepancies, refer to Resolving unknown charge issues on your Shopify bills.

## Refund Eligibility in the Event of a Billing Discrepancy

Shopify’s Terms of Service do not allow for refunds. However, if a proven error exists, discuss it with Shopify Support for review.

## Refunds for Shopify App Store Purchases

For charges from apps purchased through the Shopify App Store, contact the app developer directly, as Shopify does not handle these refunds.



## Requesting a Refund


# How to request a refund or credit for Shopify App Store purchases

When you request a refund or credit for an app, the process can vary depending on how the payment was handled:

- Payments processed by Shopify: If the charge for the app was processed through Shopify, then the app's developer can issue a refund or give you a credit. Credits are applicable to future purchases in the Shopify App Store and documented on your subscription bill.
- Payments processed externally: If the charge was processed outside Shopify, then the refund will be handled by the developer using the original payment method.

Always check the app's listing page or the developer's homepage for specific details on their refund policy as approval may depend on these terms.

**Steps:**

- Visit the Shopify App Store and search for the app.
- Click the app, and then click Get support.
- Provide your information and a message regarding your request, and then click Send message.

Replies from the developer will be sent to the email address associated with your Shopify account.

## Uninstalling an app

If you decide you no longer need an app, then you can uninstall it directly from your Shopify admin.

## Refund policy for misspelled domains

Shopify doesn't issue refunds to merchants, including requests for refunds or credits for unused services, misspelled domains, or cases where merchants are ineligible for credits. For details on Shopify's refund policy, refer to Section 5.10 of the Shopify Terms of Service.

## Understanding transaction fee policies

When you cancel an order on Shopify, the transaction fee associated with that cancellation won't be refunded to your account nor credited back.

Transaction fees are separate from Shopify Pay.

## Managing stores and organizations

*Source: https://help.shopify.com/en/manual/your-account/manage-orgs-and-stores*

### Change or transfer ownership

*Source: https://help.shopify.com/en/manual/your-account/manage-orgs-and-stores/change-transfer-ownership*

## Change or transfer ownership

##### Plan requirement

If your store or organization is on the Shopify Plus plan, then you can create stores in your organization through your Shopify admin. For assistance with transferring or removing stores, or other complex store management tasks, contact Plus Support.

If your store or organization is on a pricing plan other than Shopify Plus, then you can change ownership of a store or organization that you own to a new owner in either of the following ways:

- For existing users: Change ownership to a user who already has access to your store through the Settings > Users page
- For new owners: Transfer ownership to someone outside your store through the Settings > General page

These steps work whether your store is part of an organization or not. If you're considering selling your store, then you can also find guidance on preparing your store for sale.

### Considerations for changing ownership

Review the following considerations before you change ownership of a store or organization to an existing user:

- If your store or organization is on the Shopify Plus plan, then you can transfer stores through your Shopify admin. For assistance with complex store management tasks, you can contact Plus Support. Learn more about adding an existing store to your organization.
- The store owner has complete access to every part of the Shopify admin. If the store is part of an organization, then the organization owner also has complete access to the store, but cannot change store ownership unless they're also the store owner.
- An organization must have at least





## Changing ownership to an existing user

If you have an organization with only one store, and remove that store from the organization, then the organization is deleted.
- A store can have only one owner.
- Only the store owner can change or transfer ownership of a store.

You can change the ownership of a store or an organization to an existing user within your store or organization.

If you want to change the ownership of your organization to someone without a user account in your organization, then you must invite them first.

- From your Shopify admin, go to Settings > Users.
- Click the name of the current store owner. You must be the store owner.
- In the Roles section, click the button next to the Store owner role, and then click View stores.
- In the View stores dialog, select the store that you want to change ownership of.
- In the Store owner section, click Change ownership.
- In the dialog, enter the new store owner's email address. The new store owner must be an existing user in the Users section of your Shopify admin settings.
- Click Change store ownership. You might need to re-authenticate depending on how recent your last login was. Follow the suggested verification method to verify your account.

- From your Shopify admin, go to Settings > Users.
- Click the name of the current store owner. You must be the store owner.
- In the Roles section, click the button next to the Store owner role, and then click View stores.
- In the View stores dialog, select the store that you want to change ownership of.
- In the Store owner section, click Change ownership.
- In the dialog, enter the new store owner's email address. The new store owner must be an existing user in the Users section of your Shopify admin settings.
- Click Change store ownership. You might need to re-authenticate depending on how recent your last login was. Follow the suggested verification method to verify your account.
- From your Shopify admin, go to Settings > Users.
- Click the name of the current organiza


## Changing Store Ownership

To change store ownership, follow these steps:

- In the Organization owner section, click Change ownership.
- In the dialog, enter the new store owner's email address. The new organization owner must be an existing user in the Users section of your Shopify admin settings.
- Click Change organization ownership. You might need to re-authenticate depending on how recent your last login was. Follow the suggested verification method to verify your account.

From your Shopify admin, go to Settings > Users.

Click the name of the current organization owner. You must be the organization owner.

In the Organization owner section, click Change ownership.

In the dialog, enter the new store owner's email address. The new organization owner must be an existing user in the Users section of your Shopify admin settings.

Click Change organization ownership. You might need to re-authenticate depending on how recent your last login was. Follow the suggested verification method to verify your account.

### Considerations for Transferring Ownership

Review the following considerations before you transfer ownership of a store to a new owner outside of your store or organization:

- If you decide to transfer a store outside of your organization, you might want to sell your store.
- If you haven't met your billing threshold when you transfer ownership of a store to a new owner, the new owner is responsible for paying any outstanding bills. Learn more about additional preparations for transferring a store to a new owner.
- When you change ownership of a store in your organization, or group the store to another organization that you own, users keep their store permissions, but their organization permissions are removed. You or the new store owner might need to review staff permissions after you change the store's owner or organization.
- An organization must have at least one store. If you have an organization with only one store, and remove that store from the organization, the organization will be deleted.





# Preparations for transferring ownership

##### Note

This preparations list isn't exhaustive. There might be other considerations that apply to your store.

Before you transfer your store, review the following preparations:

- Ensure that your Shopify store is up-to-date, your store's inventory is accurate, and all store functions and operations are working as intended.
- If you have purchased a custom domain for your store, then you must transfer ownership of the domain to the new owner as well.
- Have a business valuation completed to calculate the fair market value of your business.
- Identify which business data and information you need to retain for your records after the sale. For example, save your bills by exporting your billing history. If you're using Shopify Payments, then consider exporting your payout history and transactions.
- Determine if any existing contracts or obligations will be impacted by the sale of your store to a new owner. If you're using Shopify Capital or Shopify Credit, then you will be unable to transfer your store. If you have an active Shopify Balance, then you must empty your Balance account and contact Shopify Support for further assistance with a store ownership transfer.
- Outline any requirements that must be maintained with the new ownership, such as employment contracts for current staff, existing brand assets or marketing guidelines, or existing contracts or professional relationships with third parties, such as fulfillment services or payment processors.
- If you haven't met your billing threshold when you transfer ownership of a store to a new owner, then the new owner is responsible for paying. You might want to factor this into your transition plan.
- Create a plan to transition your business to new ownership, including the timeline. Depending on the size and complexity of your business, onboarding a new owner to your brand and store processes can take days to months.
- If the business information connected to





# Selling your store

To learn more about selling your business, refer to [How To Sell Your Ecommerce Business](https://www.shopify.com/blog/how-to-sell-your-ecommerce-business) and [Business Valuation: How To Calculate the Value of Your Business](https://www.shopify.com/blog/business-valuation) on the Shopify blog.

You can sell your Shopify store to another entrepreneur and earn money from the sale.

Shopify store owners must independently conduct all sales of their Shopify stores separately from the Shopify platform. If you don't have a buyer willing to take over ownership of your store, then you can post your store for sale on third-party online business marketplaces that broker the sales of ecommerce businesses between sellers and customers.

Business marketplaces include the following examples:

- Flippa
- Business Exits
- Acquire.com

Each third-party marketplace has different requirements and listing steps, and might include additional independent valuations of your business, legal resources, and brokers to help you find a buyer and complete the sale. Third-party marketplaces often charge additional fees for their services, which aren't set, controlled, or collected by Shopify.

After identifying a buyer, contact a legal professional for assistance with documentation relating to the sale of your store, including drafting a contract of sale with any requirements or agreements for both parties outlined.

## Checklist for preparing your store for a transfer

Depending on the complexity of your business, there might be other steps required to completely transfer ownership that apply to your store.

Update the business contact information for your store in the General settings page of your Shopify admin, including the store email, store phone, and business address.

Update the store notification information to that of the new owner, such as the email address for new order notifications.

Update the contact details for any custom domains.





```markdown
## Transfer Ownership of Your Store

If you've purchased a custom domain from Shopify, then follow the steps to edit your contact information.

Follow the steps to update your billing information to the new owner's billing information. If you have any third-party apps that have your billing information outside of Shopify, then update your billing information to the new owner's billing information as well.

Update your store's payout information to the bank account of the new owner. Do this for all active payment methods your store supports.

- If you're using Shopify Payments, then follow the steps to edit the bank account information on file. You also need to update your tax details.
- If you're using third-party payment providers (such as PayPal), then switch the account associated with the store to that of the new owner, or transfer ownership of the associated account to the new owner from within the payment provider platform.

Follow the steps to officially transfer ownership of the store to the new owner. This removes account owner permissions from your Shopify login, so some parts of the store's Shopify admin (such as payment and billing information) will become restricted to you.

## Transfer Ownership Outside Your Store or Organization

You can transfer a store to a new owner outside of your organization.

After you initiate the transfer, you can review the status of the transfer on the Settings > General page of your Shopify admin.

To cancel the transfer, click Cancel transfer in the Store transfer section. You can cancel the transfer only when the transfer is in progress.

### Steps:

- From your Shopify admin, go to Settings > General.
- In the Organizations and store transfers section, click Manage.
- Select Transfer store to a new owner outside your business, and then click Continue.
- You might need to re-authenticate to continue. Click Authenticate to follow the steps to authenticate your account.
- Enter the email address for the new owner.
- Click Transfer.

From your Shopify
```

# Accept ownership of a transfer

When ownership of a store or organization is transferred to you, you receive an email notification with a link to complete the transfer.

You can add the store directly to one of your existing organizations, create a new organization, or transfer the store without adding it to an organization.

If you skip the organization transfer, then store ownership is transferred to your account as a single store. You can still complete the steps to group the store to your organization at a later time.

## Steps:

- From the store transfer email notification, click Get started.
- Log in to your Shopify account.
- Click Accept store.
- Accept store ownership transfer using one of the following options:
    - To add the store to your existing organization, click the organization that you want to transfer a store to.
    - To create a new organization and add a store to it, click Create new organization, enter a name, and then click Confirm.
    - To complete the transfer without adding the store to an organization, click Skip this step.

## Managing names for your organization

The Settings > Organization section of your Shopify admin displays your organization's name and a list of the stores in your organization. Each store in your organization displays the following information:

- The store name.


# Store Identifiers

A two-letter or three-letter store identifier and default icon or a custom icon.
- The store's myshopify.com URL.

You can perform the following actions from the Organization page of your Shopify admin settings:

- Change your organization's name.
- Review and access the stores in your organization.
- Manage store identifiers for the stores in your organization.
- Create a store. Learn more about managing stores in your organization.
- Search for and filter stores in your organization.

To manage details for stores in your organization, go to the Settings > General page of your Shopify admin for that store. Learn more about managing store details.

## Update Organization Name

Only the organization owner can edit the organization name.

### Steps:

- From your Shopify admin, go to Settings > Organization.
- Click the icon next to your organization name.
- Enter the new name.
- Click Save.

From your Shopify admin, go to Settings > Organization.

Click the icon next to your organization name.

Enter the new name.

Click Save.

## Store Identifiers

Store identifiers include your store's internal name, initials, and icon. Identifiers are used by partners, users, and store staff to identify stores in your organization. Ensure that the store identifier is meaningful so that users can select stores easily.

The store initials are displayed as a two-letter or three-letter abbreviation in the global navigation menu. By default, the store initials are based on the first letters of a store's name. For example, a store with the name Svenshirtshas the initials "Sve".

You can add the store's internal name and initials when you create a store, and update them as needed. The internal store name and initials don't affect what's displayed in your store or in any customer communications.

### Update Internal Store Name and Initials

If you change a store's internal name and initials, then they should be unique. Stores with identical names or initials make it difficult for 


## Managing stores in your organization

Changing the internal store name from Organization settings doesn't change the store's name. To change the store's name, update the store details from the Settings > General page of your Shopify admin.

### Steps:

- From your Shopify admin, go to Settings > Organization.
- In the Stores section, click the icon of the store that you want to update.
- In the dialog, edit the Store name field, Store initials field, or both.
- Click Save.

From your Shopify admin, go to Settings > Organization.

In the Stores section, click the icon of the store that you want to update.

In the dialog, edit the Store name field, Store initials field, or both.

Click Save.

The sidebar menu of your Shopify admin displays the new internal name and initials.

### Update a store internal icon

If you change a store's internal icon, then the new icon should be unique. Stores with identical icons make it difficult for users to identify stores. To update the store icon, navigate to the admin of that store. The new internal icon displays in the store's admin and the store's listing in your organization.

### Steps:

- From your Shopify admin, go to Settings > Organization.
- In the Stores section, click the store with the internal icon that you want to update.
- In the store's Shopify admin, click Settings.
- Next to the store name, click the store icon.
- Click Upload icon to upload a new icon for the store.
- Click Save.

From your Shopify admin, go to Settings > Organization.

In the Stores section, click the store with the internal icon that you want to update.

In the store's Shopify admin, click Settings.

Next to the store name, click the store icon.

Click Upload icon to upload a new icon for the store.

Click Save.

The sidebar menu of your Shopify admin displays the new internal icon.

### Creating stores

Source: https://help.shopify.com/en/manual/your-account/manage-orgs-and-stores/manage-orgs


## Creating stores

### Plan requirement

If your store or organization is on the Shopify Plus plan, then you can create stores in your organization through your Shopify admin. For assistance with transferring or removing stores, or other complex store management tasks, contact Plus Support.

If your store or organization is on a pricing plan other than Shopify Plus, then you can create a new store in your organization from the Organization page of your Shopify admin settings.

If your organization is on the Shopify Plus plan, then refer to Overview of expansion stores on Shopify Plus plan organizations for steps on adding an expansion store to your organization.

#### User permission requirements

The following users can create stores in an organization:

- The organization owner.
- Users with the Organization administrator organization role.
- Users with the Stores organization permission.

### Create a new store

You can change the myshopify.com URL that you select for your new store after it's created, but you can only change it one time. Learn more about choosing a new myshopify.com domain.

To create a new store in an organization, you need to have the required user permissions. When you create a store in an organization, you become the new store's owner. You can change the store owner after you create the new store.

##### Steps:

- From your Shopify admin, go to Settings > Organization.
- Click Create store.
- Fill out the set up form questions. You can also click I don't want help setting up to skip this step.
- Select a plan, or click Skip, I'll decide later.

From your Shopify admin, go to Settings > Organization.

Click Create store.

Fill out the set up form questions. You can also click I don't want help setting up to skip this step.

Select a plan, or click Skip, I'll decide later.

You can now log in to the store and start adding details.


```markdown
## Configuring Store-Specific Settings and Information

To configure settings for a specific store, such as its payment providers or shipping settings, use that store's Shopify admin.

If your organization is on the Shopify Plus plan, then contact Shopify Plus Support to make any of the following changes:

- Change a store from development to production.
- Deactivate or close a store.
- Downgrade your store's Shopify subscription plan.

## Accessing a Store

If you're the organization owner or a user with the Organization administrator role, and someone other than you creates a store in that organization, then you won't be able to access that store directly after it's created. In order to gain access to a specific store, you'll need to first go to the Organization page of a store in the organization that you do have access to, and then select the new store.

After you have accessed the new store from your the Organization page of your Shopify admin settings, you can access the store as usual.

### Steps:

- Log into the Shopify admin of one of the stores in the organization that you already have access to.
- From your Shopify admin, go to Settings > Organization.
- In the Stores section, click the name of the store that you want to access.

## Group a Store to an Organization

*Source: https://help.shopify.com/en/manual/your-account/manage-orgs-and-stores/manage-orgs/group-store*

### Plan Requirement

Grouping a store to an organization is available only to stores and organizations on plans other than the Shopify Plus plan.

You can add an existing store to a new organization, or group a store to a different organization that you own. You can also group two stores to create a new organization. Grouping stores into organizations can let you manage multiple stores with shared users and centralized settings.

If you want to add a new store to an existing organization, then create a store instead.

### Eligibility Requirements

All stores must meet eligibility requirements.
```

# Requirements for Grouping Stores to an Organization

Stores and organizations on the Shopify Plus plan cannot be grouped. Instead, contact Shopify Plus Support.

You must have at least two stores to group to create an organization.

You must be the store owner of all stores that you want to group.

You cannot create an organization from stores that have INR billing currency.

All stores within an organization must have the same billing currency. For example, you can create an organization with two stores that have USD billing currency. Any stores that have CAD billing currency will not be eligible to add to your organization.

After the billing currency for the organization has been set, it cannot be changed.

## Considerations for Moving Your Store

### User Permission Considerations

When grouping a store in your organization to a new owner or another organization you own, users keep their store permissions, but their organization permissions are removed. You or the new store owner might need to review staff permissions after you complete a grouping.

After you create a new organization, users who were assigned user management or billing might have their permissions removed because these are now organization permissions. Review user permissions to ensure they're assigned the correct roles after you've created your new organization.

### Billing Organization Permission and Finance Store Permission Considerations

After you group a store in an organization, the following Finance store permissions are moved to the Billing organization permissions, and are removed from all users except for the organization owner:

- View billing and receive billing emails
- Edit billing payment methods and pay invoices

Billing organization permissions apply to all stores in an organization. Because this is sensitive information, Billing permissions are only available to the organization owner.





# Managing Organizations and Stores

You can assign the following Finance store permissions to store roles in your organization:

- Manage plan
- Manage app billing
- View Shopify Payments payouts
- Manage other payment settings
- View Balance account activity
- View all Shopify Credit account activity

## Additional Considerations

- Only the organization owner can create an organization and group stores in an organization.
- If you transfer a store to a new owner or remove a store from the organization, and it's the only store in your organization, then the organization is deleted.

## Group Stores

You can group a store to a different organization that you own, or group the stores to a new organization.

### Steps:

- From your Shopify admin, go to Settings > General.
- In the Organizations and store transfers section, click Manage.
- In the Group or transfer store dialog, click Group store in an organization, and then click Continue.
- In the Group store in an organization section, choose one of the following options:
    - To group the store into an eligible organization, select the organization that you want to add or transfer a store to.
    - To group the store into a new organization, click Create organization, and then give your organization a new name.
- Click Continue.
- Review the organization details, and then click Confirm.

After you create an organization, you can add or remove stores from your organization, or group additional stores to your new organization.

## Remove a Store from an Organization

*Source: https://help.shopify.com/en/manual/your-account/manage-orgs-and-stores/manage-orgs/remove-store*

### Remove a Store from an Organization





# Plan requirement

If your store or organization is on the Shopify Plus plan, then you can create stores in your organization through your Shopify admin. For assistance with transferring or removing stores, or other complex store management tasks, contact Plus Support.

If your store or organization is on a pricing plan other than Shopify Plus, then you can remove a store from an organization from the Settings > General page of your Shopify admin. If you want to move the store to a different organization, then you can group the store to a different organization or transfer the store to a new owner instead.

## Considerations

Before you remove a store from your organization, review the following considerations:

- After you remove a store from an organization, the billing payment method is removed. Update your billing payment method to ensure your store's billing isn't interrupted.
- Organization roles aren't retained if a store is no longer part of an organization. The organization owner can set these roles up again in the store after it's removed from the organization.
- As an organization owner, you can have stores owned by other users in your organization. When you remove a store from an organization, the store owner remains the same as it was in the organization. If you prefer to be the store owner, then you need to change ownership of the store owner to your account.
- If the store you remove is the only store in the organization, then the organization is deleted.

## User permission requirements

The following users can remove stores from an organization:

- The organization owner.
- Users with the Organization administrator organization role.
- Users with the Stores organization permission.

## Remove a store from an organization

To remove a store from an organization, you need to have the required user permissions.

### Steps:

- From your Shopify admin, go to Settings > General.
- Click Remove store from organization.
- Click Remove store.
- Optional: To add a bil





## Viewing stores

You can view and filter a list of the stores in your organization. The store list includes the following information:

- The store name.
- A two-letter or three-letter store identifier and default icon or a custom icon.
- The store's myshopify.com url.

If your store is on the Shopify Plus plan, then the following information is also included:

- Store status.
- Store type.

### Store status

#### Plan requirement

Store status is available only for organizations on the Shopify Plus plan.

A store's status is either active or pending Shopify Plus contract addition. By default, only active stores are displayed in the Stores section of the Organization settings. To review pending stores, click Pending.

Active stores are fully activated stores.

An active store isn't necessarily open to the public. Some setup for a new store might be required, such as adding products, staff, or sales channels.

Pending stores are newly created stores that might exceed your contract limits.

Pending stores become active after the request has been processed by Shopify and you've approved any ad

```markdown
## Store type

A store's type is its general purpose. The type might affect the billing or setup of the store, but won't restrict its features or capabilities. This feature is only available on the Shopify Plus plan.

## Managing pricing plans

*Source: https://help.shopify.com/en/manual/your-account/manage-orgs-and-stores/manage-pricing-plan*

## Managing store details

*Source: https://help.shopify.com/en/manual/your-account/manage-orgs-and-stores/manage-store-details*

## Managing store details

From the Settings > General page of your Shopify admin, you can edit and update details about your store, such as the store name and address.

The General page of your Shopify admin settings has the following sections:

- Store details: Manage your store details, such as store name, phone number, and email address in this section.
- Business details: Review your store details, such as store name, phone number, and email address in this section. If your store is part of an organization and on the Shopify Plus plan, then you can switch your store's default business entity.
- Store defaults: Manage your default currency, currency formatting, measurement and weight units, and time zone in this section.
- Order ID: Format your order IDs in this section.
- Order processing: Manage order processing settings in this section.
- Brand assets: Manage branding for your store in this section.
- Resources: Access additional Shopify resources, such as the Shopify changelog, keyboard shortcuts for navigating the admin, and the store activity log in this section.
- Organizations and store transfers: Change who owns your store by transferring ownership to a new owner (whether they're part of your organization or not), or group your store into an organization in this section.

To change your Shopify account details, refer to Managing your Shopify account.

## Manage store details

You can update your store's name, email address, and phone number.
```

## Store Details

The email address you provide is the one customers will use to contact you. You must provide an email address in the Store details section.

You can also choose to add a phone number for additional customer service. This setting is optional.

Changing your store name does not change your default myshopify.com domain name. Learn more about choosing a new myshopify.com domain name.

##### Steps:

- From your Shopify admin, go to Settings > General.
- In the Store details section, click the icon next to the store name.
- In the Edit profile dialog, under Store name, edit the store name, email address, or add or edit a store phone number.
- Click Save.

From your Shopify admin, go to Settings > General.

In the Store details section, click the icon next to the store name.

In the Edit profile dialog, under Store name, edit the store name, email address, or add or edit a store phone number.

Click Save.

- From the Shopify app, tap > Settings.
- In the Store settings section, tap General.
- In the Store details section, tap the icon next to the store name.
- In the Edit profile dialog, under Store name, edit the store name, email address, or add or edit a store phone number.
- Tap Save.

From the Shopify app, tap > Settings.

In the Store settings section, tap General.

In the Store details section, tap the icon next to the store name.

In the Edit profile dialog, under Store name, edit the store name, email address, or add or edit a store phone number.

Tap Save.

- From the Shopify app, tap > Settings.
- In the Store settings section, tap General.
- In the Store details section, tap the icon next to the store name.
- In the Edit profile dialog, under Store name, edit the store name, email address, or add or edit a store phone number.
- Tap ✓.

From the Shopify app, tap > Settings.

In the Store settings section, tap General.

In the Store details section, tap the icon next to the store name.

In the Edit profile dialog, under Store name, edit the store name, email address, or add or edit a store phone number.





## Change your store address

The address of your store is used to determine your store's location. Changing your store's country might affect the following details:

- Your subscription fees and billing currency.
- The local language and currency for your store.
- Your tax and duty obligations.
- Shipping availability.
- Your access to Shopify products and services.

The Shopify Terms of Service require you to maintain an accurate location based on your current jurisdiction.

Your legal name and business address displays on your bill. With the correct name and address listed on your Shopify bill, you might be able to claim Shopify as a business expense.

If your store uses Shopify Payments, then you need to deactivate Shopify Payments before you can change your store's country in your Shopify admin.

**Steps:**

- From your Shopify admin, go to Settings > General.
- In the Store details section, click the icon next to Billing address.
- Enter your legal business name and business address, and then click Save.

From your Shopify admin, go to Settings > General.

In the Store details section, click the icon next to Billing address.

Enter your legal business name and business address, and then click Save.

- From the Shopify app, tap > Settings.
- In the Store settings section, tap General.
- In the Store details section, tap the icon next to Billing address.
- Enter your legal business name and business address.
- Tap Save.

From the Shopify app, tap > Settings.

In the Store settings section, tap General.

In the Store details section, tap the icon next to Billing address.

Enter your legal business name and business address.

Tap Save.

- From the Shopify app, tap > Settings.
- In the Store settings section, tap General.
- In the Store details section, tap the icon next to Billing address.
- Enter your legal business name and business address.
- Tap ✓.

From the Shopify app, tap > Settings.

In the Store settings section, tap General.

In the Store details section, tap the icon next to Billing address.





## Deactivating your store

If you're the store owner and your store is eligible, then you can cancel your subscription, and your store automatically deactivates at the end of your current billing cycle.

Note: To deactivate a store that's on the Shopify Plus plan, contact Shopify Plus Support.

You can also take a pause from selling on Shopify temporarily instead without deactivating your store.

If you want to deactivate your store, but can't remember your email or password, then you can recover your Shopify login details.

Caution: Before you deactivate your store, make sure that you review and understand the terms of service.

Tip: To see more videos, visit our YouTube channel.

### Considerations before deactivating your store

Before you deactivate your store, review some considerations for how to prevent potential issues regarding closing your store.

Note: The list below isn't exhaustive. There might be other considerations that apply to your store.

Consider what store information and assets you want to retain:

- You can't create a new online store that uses the same myshopify.com domain. You can create a new store that is branded with the same name, but your myshopify.com domain is unique to each store. For example, you deactivate a store that you named Very Good Things and that had the URL very-good-things.myshopify.com. If you decide to create a new store, then you can still name it Very Good Things, but you can't use the URL very-good-things.myshopify.com.
- Save your store information by exporting CSV files.
- If you've purchased a theme, then consider downloading a backup of your theme. Themes are licensed only to the store you originally buy it for, but you can also contact Shopify Support to have the license transferred to another.


## Deactivating your Shopify store

Consider how your financial obligations will resolve:

- For more information about dealing with pending Shopify Payments payouts, outstanding third-party fees and charges, and other financial matters, refer to Understanding billing implications before pausing or deactivating your Shopify store.

Consider how your existing customers with unfulfilled orders might be impacted:

- If you sell gift cards, then you might need to resolve outstanding cards. You can export your store's gift card CSV file that contains the information that you need to resolve any outstanding cards.
- If you sell products with different purchase options (such as subscriptions or preorders), then you might need to resolve outstanding orders. Learn more about issuing refunds.
- Chargebacks can still be issued by a cardholder even if the store has been deactivated. Deactivating your store means you won't be able to submit additional evidence through the Shopify admin in the event of a chargeback.

Consider how your custom domain might be impacted:

- If you have a custom domain that you bought through Shopify, then you can transfer it to a third-party domain provider.
- If you have a custom domain that you bought through a third-party, then you can remove it from your store using your Shopify admin. If you don't remove your domain from your Shopify store before deactivating it, then you might not be able to use it for another website.
- Make sure to deactivate automatic renewal for your custom domain on your registrar's website to avoid unexpected charges.
- If you plan to deactivate your store and transfer your domain to a new platform, then be aware that Shopify's HTTP Strict Transport Security (HSTS) policy remains in effect on your domain for 90 days after you deactivate your store. This policy helps


# Cancel your subscription and deactivate your Shopify store

You can deactivate your Shopify store at any time. To deactivate a store that's on the Shopify Plus plan, contact Shopify Plus Support.

After your store automatically deactivates at the end of your current billing cycle, your Shopify subscription is canceled and you can't access your Shopify admin. If you want to log back in to your store, then you need to enter a valid payment method to reactivate your store.

**Note**

For security reasons, Shopify Support can't deactivate your store for you. You need to deactivate the store yourself.

**Steps:**

- From your Shopify admin, go to Settings > Plan.
- Do one of the following:
    - If your store is in the free trial period, then click Cancel trial.
    - If your store is on a paid plan, then click Cancel plan.
- If applicable, then review the options to switch to the Pause and build plan, or start a new store.
- If you still want to deactivate, then click Cancel plan.
- Select a reason for the deactivation.
- Optional: If available, then add a comment to explain further.
- Click Continue.
- Enter your password, and then do one of the following:
    - If your store is in the free trial period, then click Cancel trial.
    - If your store is on a paid plan, then click Cancel plan.
- Log in to the Shopify app as the store owner.
- Tap…


## Deactivating Your Store

- Tap Plan.
- Do one of the following:
  - If your store is in the free trial period, then tap Cancel trial.
  - If your store is on a paid plan, then tap Cancel plan.
- Select a reason for the deactivation.
- Optional: If available, then add a comment to explain further.
- Tap Save.
- Enter your password, and then tap Save.

- Log in to the Shopify app as the store owner.
- Tap Settings > Plan.
- Do one of the following:
  - If your store is in the free trial period, then tap Cancel trial.
  - If your store is on a paid plan, then tap Cancel plan.
- Select a reason for the deactivation.
- Optional: If available, then add a comment to explain further.
- Tap✓.
- Enter your password, and then Tap✓.

You'll receive an email to confirm that your store's deactivated. You can still re-open your store or view your past bills. Your store's information is guaranteed for 2 years. If you reactivate your store within the 2 year time frame, then you can re-open the store without rebuilding.

You can also re-open your store and pause your plan.

### Delete Your Data

Your store's information is guaranteed for 2 years, in case you decide to re-open your store. However, you can request that the personal information about your store's customers be deleted before that timeframe.

Learn more about deleting your data.

### Reactivate Your Store

If you deactivated your store and haven't reached the end of your current billing cycle, then you can reactivate your plan. If you decide to reactivate your store, then you can log back in and select a new plan.

#### Steps:

- Log in to your store as the store owner.
- Click Re-open <shop-name>.myshopify.com.
- Review the available plans, and then select a plan from the plan page.
- Enter your payment information in the Review and Subscribe section.
- Click Subscribe to reactivate your store.

## Resolving Unauthorized Use of Your Email on Shopify

*Source: https://help.shopify.com/en/manual/your-account/resolving-unauth-use-

## Resolving unauthorized use of your email on Shopify

If you suspect that your email has been used without your consent to open a Shopify store, then you can refer to the steps on this page to regain control of your information and close the account.

For detailed guidance on reporting issues with a Shopify store or merchant, including problems with orders, intellectual property infringement, or violations of Shopify's Acceptable Use Policy, refer to Report an issue with a Shopify store or merchant.

### Self-service resolution

Having your email associated with a Shopify store without your consent requires reclaiming access to the account and then shutting it down. This will only take a few steps to complete.

#### Steps:

- Use the reset your password option to regain control of any account(s) opened using your email.
- After you have reset your password, log in to the Shopify account.
- After logging in, follow the steps to deactivate the unauthorized store.

#### What happens after deactivation?

After you deactivate the Shopify store, it will become inactive and inaccessible, effectively closing all operations and transactions on the account. If you have any concerns that additional personal information was submitted in the creation of the unauthorized account, then you could also submit a data erasure request.

### Handling two-step authentication (2FA) on the account

After resetting the password and attempting to log in, you might encounter a two-step authentication (2FA) process that you cannot complete, particularly if these extra security measures were not initially configured by you.

In these scenarios, you need to reset your password and complete the login issue form. A member of the Account Security team will verify your identity and review your request to remove the existing security feature.

#### Steps:

- Reset your password.
- Complete the login issue form to submit a ticket for 2FA removal. You will need to provide an explanation of 





## Managing users

### Exporting your user management information as a CSV file

You can export your list of users, roles, groups, and user activity logs as a CSV file. Exporting user management data can help you maintain records, conduct security audits, and track account activity across your organization. Exporting this information about your organization can be a requirement when performing internal or security audits.

You can export your user management data at any time from your Shopify admin. Links to the CSV files are sent to your email address, and you must log in to your Shopify account to download the files. For security purposes, you must be the organization owner or an organization administrator to access the exported CSV files.

Links to download the CSV files expire after 7 days.

### Export your user list as a CSV file

You can export your list of users as a CSV file. Links to CSV files are sent to your email address, and you must be logged in to your Shopify account to download the files.

The user CSV file contains the following information about each of your users:


## Exporting Users, Roles, and Groups as CSV Files

Users that are assigned multiple roles or multiple stores display in multiple rows in the CSV export, with 1 row per role and store assignment. Fields without applicable information are left blank, such as when a user doesn't have an assigned role or group.

### Exporting Users

Steps:

- From your Shopify admin, go to Settings > Users.
- Click Export.
- In the Export users dialog, click Export.

From your Shopify admin, go to Settings > Users.

Click Export.

In the Export users dialog, click Export.

When the CSV arrives in your email inbox, click Download file to download the CSV file to your device. The option to download the file expires after 7 days.

### Exporting Roles

You can export your list of roles as a CSV file. Links to CSV files are sent to your email address, and you must be logged in to your Shopify account to download the files.

The roles CSV file contains the following information about each of your roles:

- If the value is empty, then manager approval isn't required.
- If the value is TRUE, then manager approval is enforced.

Roles with multiple permissions display in multiple rows in the CSV export, with 1 row per permission or app. Fields without applicable information are left blank.

Steps:

- From your Shopify admin, go to Settings > Users.
- Click Roles.
- Click Export.
- In the Export roles dialog, click Export.

From your Shopify admin, go to Settings > Users.

Click Roles.

Click Export.

In the Export roles dialog, click Export.

When the CSV arrives in your email inbox, click Download file to download the CSV file to your device. The option to download the file expires after 7 days.

### Exporting Groups

Plan requirement: Exporting groups is available only to stores on Shopify Plus.

You can export your list of groups as a CSV file. Links to CSV files are sent to your email address, and you must be logged in to your Shopify account to download the files.

The group CSV file contains…


# Groups

You can export your user activity logs as a CSV file. Links to CSV files are sent to your email address, and you must be logged in to your Shopify account to download the files.

## Export your user activity logs as a CSV file

The user activity log CSV contains up to the last 6 months of data. Events that occurred over 6 months ago from the time of the export aren't included in the CSV file.

The user activity log CSV file contains the following information about each of your events.

### Steps:

- From your Shopify admin, go to Settings > Users.
- Click Security, and then in the User activity logs section, click View.
- Click Export.
- In the Export activity logs dialog, click Export.

From your Shopify admin, go to Settings > Users.

Click Security, and then in the User activity logs section, click View.

Click Export.

In the Export activity logs dialog, click Export.

User activity log exports can take awhile. When the CSV arrives in your email inbox, click Download file to download the CSV file to your device. The option to download the file expires after 7 days.

## Groups

*Source: https://help.shopify.com/en/manual/your-account/users/groups*

### Plan requirement

Groups are available only for organizations on the Shopify Plus plan.

A user group is a collection of users that share certain roles. For example, you can add a North American Customer Support group for cust


## User Groups and Roles

User groups are used to manage access for teams, such as customer support users or a B2B Sales Team. When a user is assigned to a group, they automatically gain any roles assigned to that group. A user can be a member of multiple groups.

Removing a user from a group revokes the roles assigned through that group. Deleting a group also removes all associated roles and stores from any users previously assigned to it.

### Create a Group

- From your Shopify admin, go to Settings > Users.
- Click Groups.
- Click Add group.
- Enter a name and a description for the group.
- Click Assign.
- Select a role to assign to the group. If assigning a store role, select the relevant store. Repeat for each desired role.
- Click Save.

### Assign a New Role to a Group

- From your Shopify admin, go to Settings > Users.
- Click Groups.
- Click the group you want to modify.
- Click Assign.
- Select a role to assign to the group. If assigning a store role, select the relevant store. Repeat for each desired role.
- Optionally, remove a role by clicking … > Remove role next to it.
- Click Save.


## Duplicate a group

You can duplicate the roles and store assignments for an existing group.

### Steps:

- From your Shopify admin, go to Settings > Users.
- Click Groups.
- Click the group that you want to duplicate.
- Click Actions > Duplicate.
- In the Names section, enter a new name for the duplicated group.
- Optional: Make any of the following changes: In the Description section, enter a description for the duplicate group. In the Roles section, assign or remove roles, or edit store access for assigned roles.
- Click Save.

From your Shopify admin, go to Settings > Users.

Click Groups.

Click the group that you want to duplicate.

Click Actions > Duplicate.

In the Names section, enter a new name for the duplicated group.

Optional: Make any of the following changes:

Click Save.

## Delete a group

- From your Shopify admin, go to Settings > Users.
- Click Groups.
- Click the group that you want to delete.
- Click Actions > Delete.
- Click Delete to confirm.

From your Shopify admin, go to Settings > Users.

Click Groups.

Click the group that you want to delete.

Click Actions > Delete.

Click Delete to confirm.

## Assign a group to a user

- From your Shopify admin, go to Settings > Users.
- Click the user that you want to add to the group.
- Click Assign.
- Select the group that you want to assign to the user.
- Click Save.

From your Shopify admin, go to Settings > Users.

Click the user that you want to add to the group.

Click Assign.

Select the group that you want to assign to the user.

Click Save.

## Assign a group to users in bulk

- From your Shopify admin, go to Settings > Users.
- In the Users list, select the checkboxes for the staff that you want to assign a role to.
- Click Assign user group.
- Select a role from the drop-down menu, and then click Done.

From your Shopify admin, go to Settings.

```markdown
## Inviting users

You can invite staff members to your store or organization by creating users in your Shopify admin and assign them roles to limit their access to parts of your store or organization. Learn more about roles, and the available permissions for different role categories.

If you have Shopify POS, then you can also set up POS only staff who don't have access to your Shopify admin. Learn more about adding POS staff.

The number of users that you can add depends on your plan. Learn more about the maximum number of users for each plan.

If you want to invite a collaborator, then refer to Collaborator accounts.

### User permission requirements

The following users can manage users in the Shopify admin:

- For single stores not on the Shopify Plus plan, the following types of users can manage users: The store owner. Users with the Administrator store role.
- For organizations, or for a store on the Shopify Plus plan, the following types of users can view and grant access requests: The organization owner. The store owner.
```

## Inviting Shopify admin users

This feature is available only for locations that are currently on the Shopify POS Pro subscription.

The following types of users can manage POS staff from the Point of Sale channel or from Shopify POS:

- The store owner.
- The organization owner.
- POS staff with the Manage Point of Sale staff permission.

If your store is on the Basic or Starter plans, then you can't add users. Review the maximum users for each plan.

After you invite a user, the staff member receives an email invitation to complete the set up of their user account. Invitations to create a staff login expire in seven days. If the invitation isn't accepted within seven days, then remove and re-add the user to send a new invitation.

Users who haven't completed their accounts have the Pending status in the Settings > Users section of your Shopify admin.

Steps:

- From your Shopify admin, go to Settings > Users.
- Click Add users.
- Enter the email address of the user. This email is where they'll receive the invitation as well as any email notifications relating to your store.
- In the Roles section, select at least one role to assign to the user.
- Optional: In the Permissions summary section, review the permissions for all assigned roles. If there are permissions that you don't want to include, then you can edit a role or create a new role.
- In the Two-step authentication section, select whether two-step authentication is required or not when the user logs in through a browser.
- Click Save.

From your Shopify admin, go to Settings > Users.

Click Add users.

Enter the email address of the user. This email is where they'll receive the invitation as well as any email notifications relating to your store.

In the Roles section, select at least one role to assign to the user.

Optional: In the Permissions summary section, review the p


```markdown
## Managing users

Eligible users can manage users from the Settings > Users page of your Shopify admin.

### Considerations for managing users

Review the following considerations for managing users in your Shopify admin.

#### Role category and user type availability requirements

You can create the following types of users and assign different roles depending on your pricing plan:

- Stores and organizations on all plans other than the Basic or Starter plans can add users to the Shopify admin and assign store roles to users.
- All organizations can assign roles managed by Shopify to Shopify admin users.
- Stores and organizations on the Shopify Plus plan can assign custom organization roles to Shopify admin users.

#### User and staff management permission requirements

The following users can manage roles:

- For single stores not on the Shopify Plus plan, the following types of users can manage roles: The store owner.

## Accepting an invitation

If you receive an invitation to join a Shopify store or organization, then you have seven days to accept the invitation.

##### Steps:

- From the invitation email, click Accept invite.
- Log in to your Shopify account.
- Optional: If you don't have a Shopify account, then create a Shopify account, enter the following information:
  - Email address
  - First name and last name
  - Optional: Phone number
  - Password
- Click the name of the store that you're invited to join.

After seven days the link will expire. If the link in your invitation email no longer functions, then you need a new invitation. Contact the administrator that sent you the invitation to request a new one.

In the Two-step authentication section, select whether two-step authentication is required or not when the user logs in through a browser.

Click Save.

Permissions for all assigned roles. If there are permissions that you don't want to include, then you can edit a role or create a new role.
```

## Assign a role to a user

You can assign one or more roles to a user. If a user has more than one role assigned, then that user is granted the cumulative permissions from all the user's assigned roles.

##### Steps:

- From your Shopify admin, go to Settings > Users.
- In the Users list, select the user that you want to assign a role to.
- In the Roles section, click Assign.
- In the Roles and groups section, click > Edit store access, and then select the stores that you want the user to have access to.
- Click Save.

From your Shopify admin, go to Settings > Users.

In the Users list, select the user that you want to assign a role to.

In the Roles section, click Assign.

In the Roles and groups section, click > Edit store access, and then select the stores that you want the user to have access to.

Click Save.

## Assign a role to users in bulk

You can assign roles to users in bulk.

##### Steps:

- From your Shopify admin, go to Settings > Users.
- In the Users list, select the checkboxes for the staff that you want to assign a role to.
- Click Assign role.
- Select a role from the drop-down menu, and then click Continue.
- Select the stores that you want the user to have access to.
- Click Done.

From your Shopify admin, go to Settings > Users.

In the Users list, select the checkboxes for the staff that you want to assign a role to.

Click Assign role.

Select a role from the drop-down menu, and then click Continue.

Select the stores that you want the user to have access to.

Click Done.

## Remove a role from a user

You can remove a role from a user. Removing a role remov


## Remove a Role from a User

##### Steps:

- From your Shopify admin, go to Settings > Users.
- In the Users list, select the user that you want to remove a role from.
- In the Roles and groups section, click Remove role for the role that you want to remove.
- Click Save.

From your Shopify admin, go to Settings > Users.

In the Users list, select the user that you want to remove a role from.

In the Roles and groups section, click Remove role for the role that you want to remove.

Click Save.

## Deactivate or Reactivate a User

You can deactivate a user so that the user can't log in to your store any more. For security purposes, deactivate any unused user logins. If you deactivate a user who is a Shopify Credit secondary cardholder with active cards, then their cards are automatically locked and can't be used.

##### Steps:

- From your Shopify admin, go to Settings > Users.
- Click the user's name.
- Click Suspend access.
- Click Suspend.

From your Shopify admin, go to Settings > Users.

Click the user's name.

Click Suspend access.

Click Suspend.

You can reactivate the user at anytime by clicking Reactivate. If you reactivate a user who is a Shopify Credit secondary cardholder with active cards, then their cards are automatically unlocked.

## Remove a User from Your Store

If one or more users share the account that you want to delete, then create a separate user for your active user first.

If you remove a user who is a Shopify Credit secondary cardholder with active cards, then their cards are automatically canceled and can't be used.

##### Steps:

- From your Shopify admin, go to Settings > Users.
- Click the user's name.
- To permanently remove the user from your store, click Remove user name.
- Enter the password for the account that you're signed into, and then click Remove.

From your Shopify admin, go to Settings > Users.

Click the user's name.

To permanently remove the user from your store, click Remove user name.

Enter the password for the account that you're signed in


# Removing Users

To remove a user from your store, and then click Remove.

The user is removed permanently from your store, and is no longer available from your Shopify admin. You can't undo this action.

## Revoke Device Permissions

If an existing user uses a device or an application to access your Shopify store, but lose the device, then you can log the user out and require them to log in again. This can help prevent unknown users from accessing your store.

### Steps

- From your Shopify admin, go to Settings > Users.
- Click the user's name.
- Click Revoke Access next to the device or application.
- Click Revoke to confirm.

From your Shopify admin, go to Settings > Users.

Click the user's name.

Click Revoke Access next to the device or application.

Click Revoke to confirm.

Your users can't access your store using that device without logging in again.

## Roles

Source: https://help.shopify.com/en/manual/your-account/users/roles

## Permissions

Source: https://help.shopify.com/en/manual/your-account/users/roles/permissions

## Searching and Filtering Users

Source: https://help.shopify.com/en/manual/your-account/users/searching-and-filtering-users

## Searching and Filtering Users

You can filter, search, or sort users from the Settings > Users index page of your Shopify admin. Searching and filtering users can help you quickly find specific team members and manage their access.

Learn more about searching, filtering, and sorting your list views in the Shopify admin.

### User Statuses in the Shopify Admin

The following describes the statuses that users in your store or organization can have for the Shopify admin.

### Search and Filter in the Shopify Admin

You can filter the user list or search for a user from the Settings > Users page of your Shopify admin. You can filter your users in the following ways:

- Search by user name or email using the search bar.
- Filter by type using the User type drop-down menu option.


## Filter users

- Filter by role using the Role drop-down menu option.
- Filter by two-step authentication using the Security drop-down menu option.
- Filter by legacy access to migrate users to role-based access control using the Legacy access drop-down menu option.

### Steps:

- From your Shopify admin, go to Settings > Users.
- Click the icon.
- Do any combination of the following actions:
  - In the search bar, enter all or part of a user name or email address.
  - Click Add filter +, click a filter option from the list, and then select filter value.
  - Click Add filter + to add any additional filters.

- From the Shopify app, tap > Settings.
- Tap Users.
- Do any combination of the following actions:
  - In the search bar, enter all or part of a user name or email address.
  - Tap Add filter +, tap a filter option from the list, and then select filter value.
  - Tap + to add any additional filters.

## Change the sort order of users

You can change the sort order of your user list on the Users index page of your Shopify admin settings. By default, users are listed in alphabetical order by name from A-Z.

### Steps:

- From your Shopify admin, go to Settings > Users.
- Click the icon, and then select an option from the list.

- From the Shopify app, tap > Settings.
- Tap Users.
- Tap the icon, and then select an option from the list.





## Security settings for users

### Collaborator accounts

Collaborators are Shopify Partners who you've allowed to access your store or organization. Collaborator accounts are similar to regular user accounts, but offer additional benefits. For example, Shopify Partners have access to training courses, Shopify's product roadmap, and other resources to help you run your business. Collaborators can log in to your store from their Partner Dashboard or from the Shopify mobile app. Collaborator access to your store can be managed and removed from your Shopify admin. Collaborators don't count towards your store's user limit.

Only eligible users can access and manage collaborator accounts.

### Considerations for collaborator accounts

Review the following considerations for adding collaborator accounts to your store or organization.

Note: To help ensure the security of your store, Partners must activate two-step authentication to use a collaborator account. Two-step authentication helps prevent security breaches that can lead to unauthorized store access. Without two-step authentication activated, collaborators cannot log in to your store.

#### Collaborator accounts for both stores and organizations

- You can create roles for collaborators with the permissions that they require. For example, if a collaborator requires access to your shipping profiles, then you need to create a role with View products and Manage settings permissions.


# Collaborators

Collaborators can request and be given all available permissions in your store. Carefully consider which permissions a collaborator needs to complete their tasks. Learn more about store-level permissions for roles.

- You must provide the collaborator with a request code. The collaborator must enter this code when they submit a collaborator request. Only the Partners who you share the code with can request access to your store. You can also generate a new access code, so that anyone with an outdated access code can no longer request access to your store.
- Collaborators don't have access to Shopify POS.
- You can't transfer store or organization ownership to a collaborator.
- On the Users index page of your Shopify admin, filter by User type > Collaborators filter to display all the collaborator accounts on your store or organization.
- If a collaborator user hasn't logged into your store within 90 days, then their access will automatically expire. You can reinstate access for a collaborator user on the Users and permissions page by clicking on the user account, clicking on Actions and Reactivate user.

## Collaborators accounts for organizations

- Organization owners as well as users with the Organization administrator organization role can edit and accept the auto-generated collaborator user role, or assign existing roles to a collaborator.
- Store owners and users with the Store user administrator organization role can only assign existing roles to a collaborator, but not edit or accept the auto-generated user role.
- You can't assign all roles to collaborators. Roles for collaborator accounts have the following restrictions: You can't assign organization roles to collaborators. You can't assign the Store user administrator organization role to collaborators. Learn more about administrator roles.
- If your organization is on the Shopify Plus plan, then you can't assign collaborators to groups.
- Collaborator accounts are created per store based on the store access request.





# Managing Collaborator Requests

After a Shopify Partner submits a request to access your store, you receive an email about the request and a notification on your Shopify Home. You can manage collaborator requests in the Users section of your Shopify admin by filtering users with the Requests status.

After a collaborator has been added to your store, you can change their assigned role at any time using the same steps as managing roles for other users. Learn more about managing roles.

Each collaborator request has an auto-generated user role based on the permissions requested by the collaborator. By default, the auto-generated role uses a `<Collaborator name>x<Store name>` naming convention. You can rename this role.

You can accept or reject the request.

If a collaborator user hasn't logged into your store within 90 days, then their access will automatically expire. You can reinstate access for a collaborator user on the Users and permissions page by clicking on the user account, clicking on Actions and Reactivate user.

## Collaborator Accounts for Single Stores

- Only the following types of users can view collaborator access requests or grant collaborator access to a single store: The store owner. Users with the Administrator store role.
- You can't assign the Administrator store role to collaborators.

If you approve collaborator requests for multiple stores in your organization, then you'll have multiple collaborator accounts with the same name in your user index. You can't grant collaborators access to multiple stores. You can bulk assign the same user role to all of the collaborator user accounts across your organization.

You can accept or reject the request.


## Managing Collaborator Roles and Requests

You can remove the auto-generated role and assign one or more existing roles to the collaborator to grant them access.

To accept a collaborator request, the collaborator must have an assigned user role. Before you accept the request, you can review and edit permissions for the auto-generated user role, or assign one or more existing roles, and then remove the auto-generated role.

### Accepting a Collaborator Request

- From your Shopify admin, go to Settings > Users.
- On the Users index page, click the Requests status to filter open collaborator requests.
- Click the collaborator request that you want to manage.
- In the Roles section, manage the roles for the collaborator:
    - Review the auto-generated user role. You can edit any permissions that you want to adjust, and change the name of the user role.
    - Assign one or more existing roles to the collaborator.
    - Create a new user role and assign it to the collaborator.
- Click Accept request.

### Rejecting a Collaborator Request

If you reject a collaborator request, then the auto-generated user role for the collaborator is also removed.

##### Steps:

- From your Shopify admin, go to Settings > Users.
- On the Users index page, click the Requests status to filter open collaborator requests.
- Click the collaborator request that you want to manage.
- Click Reject request.

### Collaborator Access Code

You can assign a collaborator code in the Security section of your Users page in your Shopify admin.

After the Partner, freelancer, or agency submits their collaborator request, you can accept or reject the request.


## Request a new collaborator code

You can request a new collaborator code in the Collaborators section of your Shopify admin, where you can also find a list of your accepted collaborators.

### Steps:

- From your Shopify admin, go to Settings > Users.
- Do one of the following:
    - If your store is part of an organization, then click Users.
    - If your store is not part of an organization, then click Users & permissions.
- Click Security.
- Click the 4-digit code to copy it to your clipboard.
- Provide the 4-digit code to your collaborator.

## Change collaborator access code

You can change your collaborator request code at any time by generating a new code. After you generate a new collaborator request code, any old codes no longer work.

### Steps:

- From your Shopify admin, go to Settings > Users.
- Click Security.
- In the Collaborators section, click Generate new code.

## Remove a collaborator account

You can permanently remove a collaborator account from your store. You can't undo this action. If you want to give a collaborator access again, then the collaborator needs to resend their collaborator request.

### Steps:

- From your Shopify admin, go to Settings > Users.
- Do one of the following:
    - If your store is part of an organization, then click Users.
    - If your store is not part of an organization, then click Users & permissions.
- Click the collaborator's name.
- Click Remove collaborator account.
- Enter your password, and then click Remove.


# Collaborator FAQs

- What permissions should I give the freelancer or agency?
- Can I control a collaborator's access to specific apps and channels?
- Can a freelancer use a collaborator permission to log in to the Shopify app?
- I accidentally rejected a request from a freelancer or agency, how can I get it back?
- What should I do when I'm finished working with a collaborator?
- How do I report an issue with a freelancer or agency?
- I got an email from a freelancer or agency that I don't know or don't want to work with, what should I do?
- How do I reactivate an expired collaborator?
- I got an email from a freelancer or agency that I don't know or don't want to work with, what should I do?

### What permissions should I give the freelancer or agency?

Give only the permissions that you feel comfortable giving. If a freelancer or agency asks for certain permissions, then there might be a good reason. If you aren't sure, then ask the freelancer or agency why they need the permissions.

### Can I control a collaborator's access to specific apps and channels?

Yes. When you approve access, you can assign permissions for specific apps and channels to give a collaborator access to only certain apps and channels.

### Can a freelancer use a collaborator account to log in to the Shopify app?

Yes. However, collaborators must log in to your store at least one time through the Stores page in their Partner Dashboard before they can log in using the Shopify app.

### I accidentally rejected a request from a freelancer or agency, how can I get it back?

Ask the freelancer or agency to contact Partner Support. Partner Support will adjust the Partner's account so the Partner can send you another request.

### What should I do when I'm finished working with a collaborator?

If you no longer need help from the collaborator, then remove th


# Role and permission requirements for managing users

User management for stores or organizations is limited to the organization or store owner, administrator roles for the Shopify admin, and users with specific POS permissions for the Point of Sale sales channel.

### Eligibility requirements for user management

For stores on the Shopify Plus plan and for organizations, users exist at the organization level. The store owner and users with the Store user administrator role can manage users only for the store that they own or stores that they're assigned to. 

#### Shopify admin users

The following users can manage users in the Shopify admin:

- For single stores not on the Shopify Plus plan, the following types of users

#### How do I reactivate an expired collaborator?

You can reinstate access for a collaborator user via the Users and permissions page within your Admin settings, by clicking on the user account, clicking on Actions and Reactivate user.

#### How do I report an issue with a freelancer or agency?

First, make sure that the problem isn't because of a communication issue or mismatched expectations. Shopify isn't directly responsible for issues with freelancers or agencies. However, if you believe that a Shopify Partner isn't following the Partner Program Agreement, then fill out the Report a Partner violation form.

#### I got an email from a freelancer or agency that I don't know or don't want to work with, what should I do?

Review the request and confirm that you don't want to work with them. If you aren't expecting a request, or if you don't recognize the sender, then you shouldn't accept their request.





# Managing Users

The store owner can manage users. Users with the Administrator store role can also manage users.

- For organizations, or for a store on the Shopify Plus plan, the following types of users can view and grant access requests: The organization owner, the store owner, users with the Organization administrator organization role, and users with the Store user administrator organization role.

## Point of Sale Users

### Plan Requirement

This feature is available only for locations that are currently on the Shopify POS Pro subscription.

The following types of users can manage POS staff from the Point of Sale channel or from Shopify POS:

- The store owner.
- The organization owner.
- POS staff with the Manage Point of Sale staff POS permission.

## Maximum Number of Users for Each Pricing Plan

*Source: https://help.shopify.com/en/manual/your-account/users/users-plan-requirements*

The maximum number of users that you can add to your store or organization depends on your pricing plan. Some user types don't count towards your total number of users.

### Considerations for User Limitations

Review the following considerations for adding users to your store or organization:

- Users are available only on the Grow plan and higher. If your store is on either the Basic or Starter plan and requires the ability to add users, then you'll need to upgrade to a higher plan such as Grow, Advanced, or Shopify Plus.
- When you downgrade your pricing plan to a plan with a lower user limit, users over the limit for your new plan will be suspended in the following order: Pending users, starting with the most recently invited user, and active users based on their last login date, starting with those who have been inactive for the longest period.

### Maximum Number of Shopify Admin Users on Each Plan

The maximum number of users that you can have in your Shopify admin depends on your store’s pricing plan.

### Exempted User Types

Certain user types don't count towards your total.





# Working with Shopify Partners

The Shopify Partners program has developers world-wide who build websites, apps, and themes that help you customize your store.

The Shopify Partners program has an expectation of high standards of quality, and Shopify Partners are required to follow the Partner Program Agreement. If a Shopify Partner doesn't follow the Partner Program agreement, then action can be taken following the policies and processes that are in place.

If you believe a Shopify Partner isn't following the Partner Program Agreement, then fill out the Report a Partner violation form.

Learn more about finding Shopify Partners in the Partner Directory, apps for your store, and themes.
