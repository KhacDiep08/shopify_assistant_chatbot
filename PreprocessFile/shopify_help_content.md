# Payments

*Source: https://help.shopify.com/en/manual/payments*


*This section contains 20 subsection(s)*

## Accelerated checkouts and accelerated checkout buttons

*Source: https://help.shopify.com/en/manual/payments/accelerated-checkouts*


*This section contains 6 subsection(s)*

### Accelerated checkout buttons

*Source: https://help.shopify.com/en/manual/online-store/dynamic-checkout*


*This section contains 13 subsection(s)*

### Amazon Pay with Shopify Payments

*Source: https://help.shopify.com/en/manual/payments/accelerated-checkouts/amazonpay*


*This section contains 2 subsection(s)*

### Activating Apple Pay

*Source: https://help.shopify.com/en/manual/payments/accelerated-checkouts/apple-pay*


## Activating Apple Pay

Apple Payprovides an accelerated checkout process that lets customers pay quickly and securely through your online store. When you activate Apple Pay, it displays as a payment method in thePaymentssection of your Shopify Checkout.

When a customer pays for their order using Apple Pay, they don't need to manually enter their credit card information or shipping address. The customer taps or clicks the Apple Pay button, scans their fingerprint or uses Face ID on theircompatible device, and then their device sends the payment information to the payment provider.

You don't pay any extra fees for accepting payments with Apple Pay. You continue to pay the normal processing fees associated with your payment provider. Learn more aboutaccelerated checkouts.


### Requirements

To activate Apple Pay for your online store, you must meet the following requirements:

- You need to use a credit card payment provider that supports Apple Pay. You can useShopify Paymentswith Apple Pay. Alternatively, search for Apple Pay in the list ofthird-party payment providersinSettings>Payments.
- You must haveSSL activated on your online store's domain.
- Your store must follow Apple'sAcceptable Use Guidelines.


##### Note

If you use Stripe as your payment provider, then you don't need to add a Stripe verification file to your website. Shopify automatically manages the domain verification process for you.


#### Devices that support Apple Pay

To pay using Apple Pay on your online store, your customers must use Safari on one of the devices that arecompatible with Apple Pay.


#### Requirements for subscriptions

To let your customers use Apple Pay when purchasingsubscription productsthrough your online store, you need to meet additional requirements beyond the standard Apple Pay requirements:

- You must useShopify Payments.
- Customers must pay with a Mastercard or Visa card.

Some subscription apps might not support accelerated checkouts, such as Apple Pay, for subscription products. If you use a subscription app, then review the app's documentation or contact the app developer to confirm compatibility with Apple Pay.

If your store is password protected, then your customers can't pay for digital subscription products. Learn more aboutpassword protectionon your store.


### Activate Apple Pay

If you meet the requirements and your payment provider offers Apple Pay, then you can activate Apple Pay for your online store in your Shopify admin.


##### Steps:

- From your Shopify admin, go toSettings>Payments.
- In the section for your credit card payment provider, clickManage.
- In theWalletssection, select Apple Pay.
- ClickSave.

From your Shopify admin, go toSettings>Payments.

In the section for your credit card payment provider, clickManage.

In theWalletssection, select Apple Pay.

ClickSave.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- In the section for your credit card payment provider, tapManage.
- In theWalletssection, select Apple Pay.
- TapSave.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

In the section for your credit card payment provider, tapManage.

In theWalletssection, select Apple Pay.

TapSave.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- In the section for your credit card payment provider, tapManage.
- In theWalletssection, select Apple Pay.
- Tap✓.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

In the section for your credit card payment provider, tapManage.

In theWalletssection, select Apple Pay.

Tap✓.


#### Activate Apple Pay when using Shopify Payments in France

If your business is based in France and you use Shopify Payments, then you can activate Apple Pay for your online store in your Shopify admin.


##### Steps:

- From your Shopify admin, go toSettings>Payments.
- In theShopify Paymentssection, clickManage.
- In theAdvanced settingssection, clickManage.
- In theWalletssection, clickActivatefor Apple Pay.

From your Shopify admin, go toSettings>Payments.

In theShopify Paymentssection, clickManage.

In theAdvanced settingssection, clickManage.

In theWalletssection, clickActivatefor Apple Pay.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- In theShopify Paymentssection, tapManage.
- In theAdvanced settingssection, tapManage.
- In theWalletssection, tapActivatefor Apple Pay.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

In theShopify Paymentssection, tapManage.

In theAdvanced settingssection, tapManage.

In theWalletssection, tapActivatefor Apple Pay.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- In theShopify Paymentssection, tapManage.
- In theAdvanced settingssection, tapManage.
- In theWalletssection, tapActivatefor Apple Pay.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

In theShopify Paymentssection, tapManage.

In theAdvanced settingssection, tapManage.

In theWalletssection, tapActivatefor Apple Pay.


### Customer experience

When a customer visits your online store using acompatible device, anaccelerated checkout buttonwith the Apple Pay logo is displayed.

The customer can tap or click the button to make a purchase with Apple Pay. The shipping and billing information that they added to their Apple Pay wallet displays, as well as the cost of the order, shipping rates, and taxes. The customer then has to authenticate the purchase. The authentication process is different depending on which type of compatible device the customer is using.

When Apple Pay is active, it also displays as a payment method in thePaymentssection of the Shopify Checkout.


### Troubleshooting

If you're having issues with Apple Pay setup or your customers are experiencing problems during checkout, then review the following common issues and solutions.


#### Apple Pay isn't displayed in your Shopify admin

If you use Cybersource, Authorize.net, or First Data Payeezy, and you don't have the option to activate Apple Pay in your Shopify admin, then you need to ask your payment processor to turn on network tokenization. If you use Stripe, then ensure that you have accepted the Terms of Service specific to Apple Pay from your Stripe dashboard. If you're not sure who your payment processor is, then you should contact your bank, or to your merchant account provider.


#### Apple Pay button isn't displayed at checkout

If the Apple Pay button doesn't display in your checkout, then make sure that you meet all therequirements for using Apple Pay.

If your customer is using theBuy Buttonto pay for their order, then Apple Pay isn't offered because it's not supported by the Buy Button sales channel.

Apple Pay isn't displayed in the checkout when theCompany namefield isRequiredas part of the checkout process.


#### Apple Pay button isn't displayed in the cart drawer

If you have a cart drawer or a cart pop-up on your online store, then the Apple Pay button might not display. You canadd Javascript to your themeto make sure that the button displays in your cart drawer.


#### Apple Pay button is displayed but isn't responsive

If you use a supported Apple laptop, then check the Apple Pay wallet on your device, and make sure that the lid of your laptop is open. If your laptop is in closed-display mode, then the Apple Pay button might be unresponsive.


#### Your customer can't enter a discount code

Your customers can use discount codes with Apple Pay only if they enter a discount code on the checkout page before clicking the Apple Pay button. If you include the Apple Pay button on the cart page, then your customers can't go to the checkout page to enter a discount code. To make sure your customers can use discount codes with Apple Pay, you need todisplay the Apple Pay button on the checkout page.


#### Your customer receives an error when checking out with Apple Pay on a Mac

If your customer receives an error message when trying to check out with Apple Pay on a Mac, then there might be a communication problem between their phone and their computer. To verify connectivity, the customer must make sure the phone and the computer meet the following setup requirements:

- The phone and computer are close to each other
- Bluetooth is turned on
- The phone and computer are both logged in to the same iCloud account


#### You receive a currency error on abandoned checkouts when using Apple Pay

If you notice an error message similar to "Credit card Apple Pay currency not equal to transaction currency" in thepayment events of an abandoned checkout, then complete the following steps:

- Confirm that your international markets and currencies are set up correctly. Learn more aboutpricing in local currenciesandtesting your multiple currency setup.
- Reach out to your customer and have them confirm the following details about their Apple Pay account:That their Apple Pay account supports cross-border transactions.That there's no missing information (such as country details) on their Apple Pay profile.That there's no restrictions on their credit card imposed by their bank. The bank might also be prohibiting transactions on the card, which also needs to be resolved between the bank and the customer.

Your customer might also need to try another payment method or use a different card to complete the checkout.


#### Shipping limitations

Due to partial postal code availability from Apple Pay, carrier-calculated shipping rates in certain remote regions of Canada might be calculated incorrectly. Most Canadian addresses aren't affected by this issue.


### Other ways to accept Apple Pay

In addition to accepting Apple Pay through your online store checkout, you can also accept Apple Pay payments in person and through mobile apps.


#### Apple Pay in person

Apple Pay is available in person when you useShopify POSand a supported card reader such as theWisePad 3 card reader, theTap & Chip reader, or theChipper 2X BT card reader. This feature also works withTap to Pay on iPhone. Your customers can pay with Apple Pay by tapping their iPhone or Apple Watch on any supported card reader. The payment is processed immediately, and the customer doesn't have to produce their credit card, or enter their payment details using the keyboard of their iOS device.


##### Note

If a customer makes an in-person order over a certain amount, then they might not be able to use Apple Pay to pay for the order. These limits are usually set by the customer's bank or the card brands. Apple has more information aboutlimits when using Apple Pay in person. Limits for Apple Pay are generally higher than for tap payments using the actual credit card itself, so encourage your customers to use Apple Pay when they have it, to make higher-value tap payments more likely to be approved.


#### Apple Pay Cash

Apple Pay Cash is available if your business is located in the United States and you use Shopify POS with a supported card reader. You can offer your customers the option of paying with their Apple Pay Cash card using an iPhone or an Apple Watch. If you're located outside of the United States, then consult with your payment provider to check whether they support Discover.


##### Note

Shopify POS supports Apple Pay Cash when using theTap & Chip readeror theChipper 2X BT card reader, or when usingTap to Pay on iPhoneorTap to Pay on Android.


#### Apple Pay in mobile apps

Apple Pay is available if your store has an iOS app using theiOS Buy SDK.


### FAQ

The following are frequently asked questions about Apple Pay functionality, credit card compatibility, and order display.


#### What credit cards can my customers use with Apple Pay?

The credit card payment provider you use determines which credit cards your customers can use when they buy your products using Apple Pay. To use Apple Pay, your customers have to add their credit card information to their Apple Pay wallet. If the payment provider you use doesn't accept the type of credit card a customer adds to their Apple Pay wallet, then that customer isn't able to buy your products using Apple Pay.


#### How is an Apple Pay order displayed?

To use Apple Pay, your payment processor must support network tokenization. As a result, the last four digits of the customer's credit card number in an order's payment details aren't displayed. Instead the last four digits of the customer's Apple Pay device account number are displayed.


#### Can I accept only Apple Pay at checkout?

To offer Apple Pay at checkout, you must have at least one credit card type active on your Shopify Payments account.

### Enabling Google Pay

*Source: https://help.shopify.com/en/manual/payments/accelerated-checkouts/google-pay*


## Enabling Google Pay

Google Paylets customers pay easily and securely through your online store using an accelerated checkout process. When a customer pays for their order by using Google Pay, they don't need to manually enter their credit card information or shipping address. The customer taps the Google Pay button and Google Pay provides that information to the payment provider. Learn more aboutaccelerated checkouts.


##### Note

You don't pay any extra fees for accepting Google Pay. You continue to pay the normal processing fees associated with your payment provider.


### Google Pay requirements

To activate the Google Pay button for your online store, you need to meet the following requirements:

- You need to use a credit card payment provider that lists Google Pay as an available payment method. You can useShopify Paymentswith Google Pay in all regions except France, or you can search for Google Pay as a payment method in the list ofthird-party payment providersinSettings>Payments.
- Your store must adhere to the Google Pay APITerms of ServiceandAcceptable Use Policy.


### Activate Google Pay

- From your Shopify admin, go toSettings>Payments.
- In the section for your credit card payment provider, clickManage.
- SelectGoogle Payin theWalletssection.
- ClickSave.

From your Shopify admin, go toSettings>Payments.

In the section for your credit card payment provider, clickManage.

SelectGoogle Payin theWalletssection.

ClickSave.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- In the section for your credit card payment provider, tapManage.
- SelectGoogle Payin theWalletssection.
- TapSave.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

In the section for your credit card payment provider, tapManage.

SelectGoogle Payin theWalletssection.

TapSave.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- In the section for your credit card payment provider, tapManage.
- SelectGoogle Payin theWalletssection.
- Tap✓.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

In the section for your credit card payment provider, tapManage.

SelectGoogle Payin theWalletssection.

Tap✓.


### Google Pay customer experience

When a customer visits your online store, a button with the Google Pay logo displays.

If your customer has the Google Pay app installed, then they can tap the button to make a purchase with Google Pay. After they tap the button, their billing and shipping information displays. The customer then has to authenticate to conclude the purchase.


### Troubleshooting


#### Google Pay not showing in the Shopify admin

You can useShopify Paymentswith Google Pay in all regions except France, or you can search for Google Pay as a payment method in the list ofthird-party payment providersinSettings>Payments.


##### Tip

You can use thePayment methodsmenu on theThird-party payment providerspage in your admin to filter available third-party payment providers by which payment methods are supported, including Google Pay.


#### Discounts not applied to purchases

If Google Pay isn't applying discounts, then check that a valid address was selected in the Google Pay window. For products that don't require a shipping address, such as digital products, Google won't apply the discount.

### Exploring PayPal payment integrations and fees

*Source: https://help.shopify.com/en/manual/payments/paypal/supported-providers*


## Exploring PayPal payment integrations and fees

Because of PayPal's global availability, it's one of the most commonly used payment providers on the Shopify platform. Shopify supports the following PayPal payment integrations:

- PayPal Express Checkout
- PayPal Payflow Pro
- PayPal Wallet (only available in France and the United States)
- Venmo


##### Caution

PayPal Standard isn't an available payment method integration.


### PayPal Express Checkout

It's recommended that you use PayPal Express over PayPal Standard, as PayPal Standard is discontinued and will eventually lose support on Shopify. PayPal Express offers enhanced reliability by eliminating the need for PayPal to sendInstant Payment Notifications (IPNs)to Shopify. This reduces the risk of lost notifications that could delay order processing on the Shopify side.


#### Key features of PayPal Express Checkout

Consider the following features of PayPal Express Checkout:

- Detailed order summary: PayPal Express Checkout provides a detailed order summary with descriptions for all line items.
- Automated order cancellations: When an order is canceled on Shopify, the refund process is automated, eliminating the need for manual refunds through your PayPal account.
- Accelerated onboarding: You can start accepting payments immediately without requiring a PayPal account. Registration can be completed later after receiving payments from customers.
- One-click checkout button: PayPal Express Checkout includes a one-click accelerated checkout button, allowing customers to log in to their PayPal accounts and make payments without entering any address details. Learn more aboutaccelerated checkouts.


### Venmo integration


##### Note

To use PayPal's Venmo integration, you must be based in the United States, and using an upgraded Shopify Checkout. Learn more aboutupgrading your checkout.

Select merchants can alsoaccept Venmo using PayPal Wallet with Shopify Payments.

For more information about purchases on Venmo, visitPurchasing with Venmo Online FAQ.

Venmois an online money-transfer service that allows customers in the United States to make payments directly from the Venmo app on their mobile devices. If you're a merchant in the United States, and have PayPal Express Checkout activated in your checkout, then Venmo automatically displays as anaccelerated payment optionon your store to eligible customers.

To pay for their order using Venmo in your checkout, customers must meet the following eligibility criteria:

- Customers must be located in the United States.
- Customers must have the latest version of the Venmo app installed on their mobile device.
- Customers must use their connected browser in the Venmo app, with cookies accepted. Venmo doesn't support private browsing or incognito mode.
- Customers must have activated the online purchases setting within their Venmo app.


### Understanding fees and transaction exclusions with PayPal payment providers


#### Fees and exclusions

When using PayPal payment providers, additional fees might apply. For detailed information on fee structures and account options, reviewPayPal's account options.


#### Third-party transaction fees

Third-party transaction fees apply on all third-party and alternate payment gateways, even whenShopify Paymentsis activated. However, if you have Shopify Payments activated, then PayPal and manual payments are excluded from third-party transaction fees. Learn more aboutthird-party transaction fees.


#### Exemptions of third-party transaction fees for Shopify Plus

Stores on the Shopify Plus plan that use Shopify Payments as the primary gateway will have third-party transaction fees waived for all other payment methods used, including all PayPal integrations.


### Using PayPal for Shopify bills

Depending on your store's location, you might have the option to use PayPal topay your Shopify bills. This payment method isn't available in the United States or India. For more information, refer toAvailable payment methods for your Shopify bills.

## Activating Amazon Pay with Shopify Payments

*Source: https://help.shopify.com/en/manual/payments/accelerated-checkouts/amazonpay/amazon-pay*


## Activating Amazon Pay with Shopify Payments

Amazon Pay with Shopify Payments is a fast, easy, and trusted way for your customers to make purchases on your online store by using payment and shipping information stored in their Amazon accounts.

There's no additional fee for using Amazon Pay with Shopify Payments, and you can manage orders made using Amazon Pay through your Shopify admin. Learn more about secure checkouts fromAmazon Pay.


### Eligibility for Amazon Pay with Shopify Payments

To use Amazon Pay with Shopify Payments, you need to meet all of the following requirements:

- You're based in the United States
- You sell in USD
- You haveShopify Paymentsactivated
- You're using the most upgraded version ofShopify Checkout
- You meet and adhere to Amazon'scustomer agreement and policies


### Pricing and fees for Amazon Pay with Shopify Payments

When you activate Amazon Pay with Shopify Payments, your current Amazon Pay pricing agreement no longer applies. Instead, all Amazon Pay transactions are subject to yourShopify Payments pricing agreement, based on your subscription plan, with no additional fees for Amazon Pay transactions.

If you have Shopify Payments activated, then Amazon Pay transactions are excluded from third-party transaction fees. Learn more aboutthird-party transaction fees.


### Activate Amazon Pay with Shopify Payments

Ensure that you meet all therequirementsto activate Amazon Pay for Shopify Payments.


##### Steps:

- From your Shopify admin, go toSettings>Payments.
- In theShopify Paymentssection, clickManage.
- In the Manage section, clickManage Payment Methods.
- In theWalletssection, selectAmazon Pay.
- ClickSave.

From your Shopify admin, go toSettings>Payments.

In theShopify Paymentssection, clickManage.

In the Manage section, clickManage Payment Methods.

In theWalletssection, selectAmazon Pay.

ClickSave.

After you agree to provide your Shopify store with access to your Amazon Payments merchant account, Amazon Pay displays as an active payment provider in theShopify Paymentssection.

You don't need to use your Amazon Pay merchant account in Amazon Seller Central to manage new transactions and reporting. New orders using Amazon Pay with Shopify Payments won't be displayed in your Amazon Pay merchant account within Seller Central. Instead, all new transactions and reporting for Amazon Pay with Shopify Payments are managed in your Shopify admin and are subject to yourShopify Payments pricing agreement, based on your subscription plan.

Learn more aboutAmazon Pay with Shopify Paymentsandactivating Amazon Pay on Shopifyfrom Amazon Pay Help.


### Amazon Pay third-party integration

As of January 6, 2025, theAmazon Pay third-party integrationis no longer supported on Shopify stores. If your store is in the United States, then you can offer Amazon Pay with Shopify Payments.

Depending on your store's Shopify plan and your region, if you're using the Amazon Pay third-party integration, then transactions processed through Amazon Pay might be subject to third-party transaction fees. Additionally,Buy with Primeisn't compatible with the Amazon Pay third-party integration.

When using the third-party integration, you get paid by Amazon instead of through Shopify Payments.

Learn more aboutthird-party transaction feesandhow you get paid. For Amazon support, refer to theAmazon Payhelp center.


### Deactivate Amazon Pay with Shopify Payments

- From your Shopify admin, go toSettings>Payments.
- In theShopify Paymentssection, clickManage.
- In theWalletssection, deselectAmazon Pay.
- In theDeactivate Amazon Paydialog, clickDeactivate.
- ClickSave.

From your Shopify admin, go toSettings>Payments.

In theShopify Paymentssection, clickManage.

In theWalletssection, deselectAmazon Pay.

In theDeactivate Amazon Paydialog, clickDeactivate.

ClickSave.


### Getting paid for Amazon Pay transactions

When you activate Amazon Pay with Shopify Payments, your payouts for Amazon Pay transactions are paid through Shopify Payments. You'll no longer receive payout or transaction details from Amazon.

After you capture the payment for an order placed using Amazon Pay, you'll receive payment for your order on your next Shopify Payments payout. You canview a specific payoutto find details of each transaction included in the payout. Learn more about receiving payments throughShopify Payouts.

To find details on the Amazon Pay processing fees that you're charged, from yourShopify admin, go toSettings>Payments.


### Customer experience

After you activate Amazon Pay, eligible customers can selectAmazon Payduring checkout. The payment process is embedded into the checkout page by default so that your customers can complete their orders without having to leave your online store.

Customers that selectAmazon Paycan access the shipping address and payment information stored in their Amazon account to complete their purchase with an accelerated checkout. Their billing and shipping address is shared with Shopify. Learn more aboutaccelerated checkouts.


### Handling claims

Any claims made on Amazon Pay purchases made against theA-to-z guaranteeare handled by Amazon. If you receive a dispute email from Amazon, then you have 7 days to reply directly to the email or to complete the representation form inAmazon Seller Centralwith any evidence or required information. You can log in to your Amazon Seller Account to access information about the dispute.


### Refunds with Amazon Pay

Amazon Pay has a refund window limit of 90 days from the date of the original transaction. If you attempt to process a refund for an order after 90 days, then the following error message will display:this_payment_is_too_old_to_be_refunded_it_has_passed_its_90_day_refund_window.


```
this_payment_is_too_old_to_be_refunded_it_has_passed_its_90_day_refund_window.
```

If you need to refund a customer after the 90-day window has passed, then you need to process the refund outside of Shopify. For more information, visit theAmazon Pay Help page.

## Additional payment methods

*Source: https://help.shopify.com/en/manual/payments/additional-payment-methods*


*This section contains 5 subsection(s)*

### Activating additional payment methods

*Source: https://help.shopify.com/en/manual/payments/additional-payment-methods/activate-payment-methods*


## Activating additional payment methods

To provide your customers with more payment options at checkout, you can activate additional payment methods on your Shopify store.


### Activate additional payment methods

- From your Shopify admin, go toSettings>Payments.
- In theAdditional payment methodssection, clickAdd payment methods.
- Search and select by payment methods or by provider.
- Choose a provider from the search results, and then clickActivate.
- Enter your account credentials for the provider you chose.
- ClickActivate.

From your Shopify admin, go toSettings>Payments.

In theAdditional payment methodssection, clickAdd payment methods.

Search and select by payment methods or by provider.

Choose a provider from the search results, and then clickActivate.

Enter your account credentials for the provider you chose.

ClickActivate.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- In theAdditional payment methodssection, tapAdd payment methods.
- Search and select by payment methods or by provider.
- Choose a provider from the search results, and then tapActivate.
- Enter your account credentials for the provider you chose.
- TapActivate.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

In theAdditional payment methodssection, tapAdd payment methods.

Search and select by payment methods or by provider.

Choose a provider from the search results, and then tapActivate.

Enter your account credentials for the provider you chose.

TapActivate.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- In theAdditional payment methodssection, tapAdd payment methods.
- Search and select by payment methods or by provider.
- Choose a provider from the search results, and then tapActivate.
- Enter your account credentials for the provider you chose.
- TapActivate.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

In theAdditional payment methodssection, tapAdd payment methods.

Search and select by payment methods or by provider.

Choose a provider from the search results, and then tapActivate.

Enter your account credentials for the provider you chose.

TapActivate.

After you've activated an additional payment method, your customers will be able to use it at checkout.


### Additional payment method apps

In addition to the built-in payment methods, you can also install additional payment providers as apps from thePaymentssection in your Shopify adminSettings. However, before you can use these apps, you need to configure and activate them.

To keep information synchronized between Shopify and some additional payment providers,activity on orders that are pending payment might be restricted.


#### Install an additional payment method app

- From your Shopify admin, go toSettings>Payments.
- In theAdditional payment methodssection, clickAdd payment methods.
- Search and select by payment methods or by provider.
- Choose a provider from the search results, and then clickActivate.
- ClickInstall appto install the additional payment method app.

From your Shopify admin, go toSettings>Payments.

In theAdditional payment methodssection, clickAdd payment methods.

Search and select by payment methods or by provider.

Choose a provider from the search results, and then clickActivate.

ClickInstall appto install the additional payment method app.


#### Configure and activate your additional payment method app

You need to configure and then activate your additional payment method app before you can use it. Each additional payment method app has its own requirements for authentication and configuration, but typically, you're asked to log in or create an account with the payment provider. After you activate the additional payment method app, the payment method is visible on checkout.


##### Steps:

- From your Shopify admin, go toSettings>Payments.
- In theAdditional payment methodssection, clickAdd payment methods.
- Search and select by payment methods or by provider.
- Choose a provider from the search results, and then clickActivate.
- ClickManage.
- You're redirected to the payment provider's app where you can connect your external account.
- After configuration is complete, clickActivate.

From your Shopify admin, go toSettings>Payments.

In theAdditional payment methodssection, clickAdd payment methods.

Search and select by payment methods or by provider.

Choose a provider from the search results, and then clickActivate.

ClickManage.

You're redirected to the payment provider's app where you can connect your external account.

After configuration is complete, clickActivate.


### Where to find support for payments

You can contact your payment provider for support from thePaymentssection in your Shopify adminSettings.

- From your Shopify admin, go toSettings>Payments.
- Choose the payment provider you want to contact:

From your Shopify admin, go toSettings>Payments.

Choose the payment provider you want to contact:

- For your credit card payment provider, clickManage.
- For additional payment methods, click the name of the provider.

- ClickMore actions>Contact provider.
- Enter your message, and then clickSend.


##### Note

Support forActiveMerchant payment providerscan either be found on their website, or using the link provided in theirAboutsection.

### Cryptocurrency

*Source: https://help.shopify.com/en/manual/payments/additional-payment-methods/cryptocurrency*


## Cryptocurrency

Cryptocurrencies are a form of digital or virtual currency that can be transferred directly from person to person over the internet. Cryptocurrencies provide the following advantages to merchants:

- Fast transactions.
- Low processing fees.
- Nochargebacks.
- Local and international transactions.
- Payment conversion to any fiat currencies, such as USD or CAD.


##### Caution

You need to verify that cryptocurrencies are acceptable as a form of payment in your region before accepting them.

Cryptocurrencies are more volatile than traditional currencies. Consult with your accountant about the best way to handle cryptocurrency payments.


### Considerations for accepting cryptocurrencies

Before accepting cryptocurrencies in your online store, review the following considerations:

- You need to verify that cryptocurrencies are acceptable as a form of payment in your region before accepting them.
- You might still be chargedthird-party transaction feesfor payments processed through third-party payment gateways. Refer to your store's Shopify plan for the amount of fees charged.
- Due to longer settlement times, cryptocurrency transactions can cause overselling in flash sales. Use a direct payment method likeShopify Paymentsfor the best flash sale performance.
- There are no automatic refunds for cryptocurrency payments through Shopify. You need to refund payments manually through your payment gateway.


### Search which cryptocurrencies and providers are supported in the Shopify checkout

You can search for which cryptocurrencies are supported in the Shopify checkout by navigating to theAdd payment methodpage in thePaymentssettings page of your Shopify admin. Selecting cryptocurrencies in the search displays a list of the payment providers that support transactions using all of the cryptocurrencies that you selected.


##### Early access

Accepting USDC with Shopify Paymentsis currently in early access and isn't available to all eligible stores. You're notified in your Shopify admin when accepting USDC with Shopify Payments is available.


##### Steps:

- From your Shopify admin, go toSettings>Payments.
- In theAdditional payment methodssection, clickAdd payment methods.
- In theSearch by payment methodtab, use the search bar to search forcryptocurrencyas a keyword.
- In the search results, click the cryptocurrencies that you're interested in accepting. A list of payment providers display that offer all of the cryptocurrency options that you selected.

From your Shopify admin, go toSettings>Payments.

In theAdditional payment methodssection, clickAdd payment methods.

In theSearch by payment methodtab, use the search bar to search forcryptocurrencyas a keyword.

In the search results, click the cryptocurrencies that you're interested in accepting. A list of payment providers display that offer all of the cryptocurrency options that you selected.


### Accepting cryptocurrencies in your Shopify checkout

To accept cryptocurrencies, activate one or more of the followingadditional payment methodsfrom thePaymentspage in theSettingssection of your Shopify admin:

- Solana Paysupports transactions in United States Dollar Coin (USDC) among other currencies, and enhances customer engagement through built-in loyalty features such as non-fungible token (NFT) gating and discounts. With Solana Pay, transactions are settled in less than a second at minimal cost. For help, refer to thesesetup instructions.
- Crypto.comaccepts over 20 cryptocurrencies including Bitcoin, Ethereum, and Dogecoin. For additional help, refer to thesesetup instructions.
- BitPayaccepts 14 cryptocurrencies including Bitcoin, Bitcoin Lightning, Ethereum, and Dogecoin settled in USD. For additional help, refer to thesesetup instructions.
- DePayaccepts tokens that have liquidity on decentralized exchanges for various blockchains, such as Solana, Ethereum, Polygon, and Base. DePay is a peer-to-peer payment gateway that uses smart contracts for on-the-fly conversion. For additional help, refer tothese setup instructions.
- OpenNodeaccepts Bitcoin and Bitcoin Lightning settled in Bitcoin or fiat. For additional help, refer to thesesetup instructions.
- Strikeaccepts Bitcoin Lightning settled in USD. For additional help, refer toStrike's setup instructions.
- Lunuaccepts Bitcoin, Ethereum, USDT, USDC, BNB, XRP, and TRX settled in USD, EUR, GBP, or over 70 other fiat currencies. Lunu is is located in Europe. For additional help, refer to thesesetup instructions.
- Bit2Me Commerceaccepts a variety of cryptocurrencies including Bitcoin, Ethereum, Tether, and more. Bit2Me is located in Spain and allows for instant conversion to fiat. For additional help, refer to thesesetup instructions.
- IBEX Payaccepts Bitcoin Lightning with offices in the USA, Mexico, El Salvador and Guatemala and settles the next day in fiat. For additional help, refer to thesesetup instructions.

After youactivate a payment methodthat supports cryptocurrencies, you can accept any cryptocurrency that's supported by their service.

Activating an additional gateway doesn't impact your existing gateways. If you have issues with registration or payments for a cryptocurrency gateway, then you can contact the support channel for that cryptocurrency gateway.

### Deactivating additional payment methods

*Source: https://help.shopify.com/en/manual/payments/additional-payment-methods/deactivate-payment-methods*

*No content extracted*

### Shopify Payments

*Source: https://help.shopify.com/en/manual/payments/shopify-payments*


*This section contains 13 subsection(s)*

### Third-party transaction fees on your Shopify bills

*Source: https://help.shopify.com/en/manual/your-account/manage-billing/billing-charges/types-of-charges/third-party-charges/third-party-transaction-fees*


## Third-party transaction fees on your Shopify bills

Third-party transaction fees cover the cost for Shopify to provide a secure checkout platform and integrate with external payment providers. Transaction fees vary depending on theShopify planthat you choose, and are charged in the following circumstances:

- When you use athird-party payment providerto accept customer payments.
- When an order includesstore creditorgift cardsas a payment method, on Shopify stores created on or after May 12, 2025. For example, if your store uses Shopify Payments and a customer pays for an order using both a credit card and $10 CAD of store credit, then you're charged third-party transaction fees only on the $10 CAD of store credit.


##### Note

For Shopify stores created on or after May 12, 2025, orders that includestore creditorgift cardsas a payment method are charged third-party transaction fees on the amount paid for using store credit or gift cards. Store credit and gift card transaction fees don't apply to Shopify stores created before May 12, 2025.

When you useShopify Payments, you aren't charged third-party transaction fees for orders that are processed using the following payment methods:

- Shopify Payments
- Shop Pay
- Shop Pay Installments
- Paypal Express Checkout
- Manual payment methods such as cash, cash on delivery (COD), and bank transfers.

Stores on the Shopify Plus plan that useShopify Paymentsas their primary gateway have their transaction fees waived for all other payment methods used, including store credit and gift cards.

How your account is billed for third-party transaction fees depends on your store's transaction volume, any recurring app charges, and the payment provider that you use.

Transaction fees don't apply for POS orders or formanual payment methods, which include cash on delivery (COD), bank deposits, checks, test orders, and draft orders marked as paid or pending. Third-party transaction fees aren't returned to you when you issue an order refund.

Transaction fees are in addition to processing fees charged by your third-party payment provider.


##### Note

TheAdvanced Cash on Deliveryapp is no longer available from the Shopify App Store. You can use the standard Cash on Delivery option in yourpayment settings.


### Calculate your third-party transaction fees

Shopify uses this formula to calculate third-party transaction fees for a 30-day period:


```
[(cost of products - discounts) + tax + shipping charges] x rate
```

The rate for third-party transaction charges varies depending on yourpricing plan.


### View a breakdown of your third-party transaction fees

- From your Shopify admin, go toSettings>Billing.
- Click the bill that you want to view in thePast billssection.
- If a bill includes transaction fees, then theTransaction feessection displays the total fees for orders within specific date ranges.

From your Shopify admin, go toSettings>Billing.

Click the bill that you want to view in thePast billssection.

If a bill includes transaction fees, then theTransaction feessection displays the total fees for orders within specific date ranges.


##### Note

To view third-party transaction fees for stores on the Plus plan, in your Shopify admin, go to theBillingpage for your organization, and thenexport the billthat you want to review.

## Chargebacks and inquiries

*Source: https://help.shopify.com/en/manual/payments/chargebacks*


*This section contains 5 subsection(s)*

### Fraud analysis

*Source: https://help.shopify.com/en/manual/fulfillment/managing-orders/protecting-orders/fraud-analysis*


## Fraud analysis

Shopify’s fraud analysis helps you identify orders that could be fraudulent. Review high-risk orders to avoid potentialchargebacks. Fulfilling high risk orders can result in a higher number of chargebacks and that can result in disabling payment processing and removal from Shopify Payments.

Credit card companies can reverse funds for stolen cards after orders are fulfilled. Shopify helps you to gather evidence for any disputed charges. However, the decision to reverse funds is made by the bank that issued the credit card, not by Shopify. Shopify does not cover charge reversals from banks.

Fraud analysis is designed to work with online credit card orders, when Shopify can verify the payment. This means that some types of orders, including those that are processed offline, don’t receive recommendations.

If your store is on theBasic planand you don't haveShopify Payments, then fraud analysis includes the following:

- indicators
- support for third-party fraud apps.

If your store is on theGrow plan or higher, or you haveShopify Paymentson any plan, then fraud analysis includes the following:

- indicators
- support for third-party fraud apps
- fraud recommendations.


##### Note

Check with your third-party payment processor on the limitations of fraud analysis.


### Fraud analysis indicators


##### Tip

To see more videos, visit ourYouTube channel.

Shopify's fraud analysis provides indicators for each order. The indicators can be used toinvestigate an orderthat you think might be fraudulent. The indicators can include information such as:

- whether the credit card used for the order passes AVS checks
- whether the customer provided the correct CVV code
- details about the IP address used to place the order
- whether the customer tried to use more than one credit card.

The full analysis for an orderlists all the indicators. These indicators are marked with green, red, or grey icons to help you highlight different behaviour types.

Green indicators show information about the order that is usually seen on legitimate orders. Red indicators show information about the order that is usually seen on fraudulent orders. Grey indicators give you additional information about the order that could be useful.

Indicators can give you ideas about how to investigate an order, but they don't show you how likely it is that an order is fraudulent. If you want to know how likely an order is to be fraudulent, then you should look at the order'sfraud recommendation.


##### Note

If you want time to investigate orders before you accept payment for them, then you canset up manual payment captures.


### Third-party fraud apps

You can download apps that help with fraud prevention from theShopify App Store. Indicators and recommendations from these apps show up with Shopify's fraud analysis for each order.


### Automating your fraud prevention strategies using Shopify Flow

Reviewing orders for potential fraud can be time consuming. Fraud analysis helps you to make the decision about whether to fulfill an order. You cancreate fraud prevention workflows using Shopify Flowto automatically check your orders for potential fraud.


### Fraud recommendations

Fraud analysis gives you a fraud recommendation on all online credit card orders.

The fraud recommendation tells you if an order has a low, medium, or high risk of achargebackdue to fraud. If an order has a medium or a high risk, then it's flagged on theOrderspage with a warning symbol next to the order number.

Flagged orders are also brought to your attention inorder notification emailsif you subscribe to them.

Fraud recommendations are powered by machine learning algorithms that are trained on historical transactions across all Shopify stores. The recommendations give you the benefit of years of fraud detection experience. Shopify continuously improves these algorithms to better identify fraudulent orders.

If an order is at a high risk of fraud, then you can attempt toverify the order,cancel the order, orrefund the order.


### View the fraud analysis for an order

- From your Shopify admin, go toOrders.
- Click the number of the order that you want to review. Suspicious orders are flagged with an exclamation mark beside the order number.

From your Shopify admin, go toOrders.

Click the number of the order that you want to review. Suspicious orders are flagged with an exclamation mark beside the order number.

On the order page, you'll see a section calledFraud analysis. If your store on the Basic plan or higher, then you'll see a list of indicators, and a button to view the full analysis.

If you're using a third-party fraud app, then you'll see the app's recommendations below theFraud analysissection.

- From theShopify app, tap theicon
.
- Tap the order you want to review. Suspicious orders are flagged with an exclamation mark.

On the order page, you'll see a section calledFraud analysis. If your store is on the Basic plan or higher, then you'll see a list of indicators, and a button to view the full analysis.

- From theShopify app, tap theicon
.
- Tap the order you want to review. Suspicious orders are flagged with an exclamation mark.

On the order page, you'll see a section calledFraud analysis. If you're on the Basic plan or higher, then you'll see a list of indicators, and a button to view the full analysis.


### Fraud analysis pending

Fraud analysis typically happens immediately, but in rare cases the process can take a few minutes. If you see a message in an order stating thatfraud analysis isn't available yet, then you can try refreshing the page or check back in a few minutes. It's a good idea to wait for the fraud analysis to finish before you fulfill the order.


```
fraud analysis isn't available yet
```


### Testing fraud analysis

To test fraud analysis on your store you can use the following email addresses to simulate a high, medium, or low risk order.

- shopify.test.high@shopify.comto create high-risk recommendations
- shopify.test.medium@shopify.comto create medium-risk recommendations
- shopify.test.low@shopify.comto create low-risk recommendations

To simulate a risk level, the order must have a total value greater than zero. You must also have theShopify Payments gateway in test modeto create test orders that simulate risk level. If you use another payment gateway for your test, then your store must be on the Grow plan or higher.

### Overview of the chargeback and inquiry process

*Source: https://help.shopify.com/en/manual/payments/chargebacks/chargeback-process*


## Overview of the chargeback and inquiry process

When a cardholder has an issue with a charge on their credit card, they can contact their bank to dispute the charge. The bank then makes a chargeback or inquiry.

Chargebacks and inquiries follow a similar process, but an inquiry doesn't take money from you during the time the inquiry is under investigation. Chargebacks, however, take the disputed amount and an additional chargeback fee immediately when the chargeback is requested. If the chargeback is resolved in your favor, then the disputed amount is returned to you.


##### Caution

Shopify isn't liable for chargebacks that occur when using the Shopify platform. Shopify isn't involved in the decision making of chargeback outcomes.


### Chargeback process

Review the following common process for a chargeback:

- The cardholder disputes a credit card charge with their bank.
- The cardholder's bank sends a chargeback request to the credit card company, and takes the disputed amount and a chargeback fee from you.
- The credit card company asks you for evidence that the charge was valid.
- You gather evidence to figure out whether the charge was valid and add the evidence to the chargeback response. Learn more aboutadding additional evidence.
- After you complete your chargeback response, you forward it to the credit card company by clickingSubmit response.
- The credit card company reviews the evidence. The review can take up to 75 days after the response is submitted.
- The credit card company resolves the chargeback.

If you win the chargeback, then the cardholder's bank returns the disputed amount to you, and Shopify might refund you the chargeback fee depending on your country or region. If the chargeback is a partial win, then the cardholder's bank returns some of the disputed amount to you, and Shopify still might refund you the chargeback fee. If the cardholder wins the chargeback, then the disputed amount and the fee isn't returned to you.


##### Note

When a customer's payment method is located in a different country or region than your store, the chargeback amount is subject to exchange rates at the time of the chargeback. In these cases, you might notice small adjustments to cover any exchange rate fluctuation. These adjustments are separate from thechargeback fee, and can either be more or less than what was originally deducted.


### Chargeback fee

When a bank sends you a chargeback, they also charge you a processing fee. If the chargeback is resolved in your favor, then Shopify might refund this fee depending on your country or region. The following list provides a breakdown of the processing fee by country or region, and whether the fee is refunded when the chargeback is resolved in your favor:


### Inquiry process

Review the following common process for an inquiry:

- The cardholder disputes a charge with their bank.
- The cardholder's bank sends an inquiry request to the credit card company. The credit card company doesn't take the disputed amount from you.
- The credit card company asks you for evidence that the charge was valid.
- You gather evidence to figure out whether the charge was valid and add the evidence to the inquiry response. Learn more aboutadding additional evidence.
- After you complete your inquiry response, you forward it to the credit card company by clickingSubmit response.
- The credit card company reviews the evidence. The review usually takes 65 to 75 days after the transaction is made. In some cases, the review can take longer than 75 days.
- The credit card company resolves the inquiry.

If the inquiry is closed in your favor, then no money is taken. If the cardholder's inquiry is closed in their favor, then the credit card company might proceed with a full chargeback and take the disputed amount, plus theadditional chargeback fee.


### Insufficient funds with Shopify Payments

If you're using Shopify Payments and you encounter a situation where your payout lacks sufficient funds for a return, then the outcome varies depending on your store's location:

- Austria, Australia, Belgium, Canada, Czechia, Denmark, Finland, Germany, Ireland, Italy, Netherlands, New Zealand, Portugal, Spain, Sweden, Switzerland, United Kingdom, United States: The balance required for the refund will be debited from your bank account. This debit will occur on a day outside your regular payout schedule.
- All other countries: The remaining amount needed for the refund will be deducted from subsequent payouts until the refunded amount is fully covered.


#### Failed debit attempts with Shopify Payments

If the initial debit attempt fails, then a second attempt will be made after 3 business days. If this reattempt also fails, then you will need tochange your Shopify Payments bank accountor repay the negative balance manually.

### Reasons for a chargeback or inquiry

*Source: https://help.shopify.com/en/manual/payments/chargebacks/chargeback-reasons*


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

Learn more aboutadding additional evidence when resolving chargebacks.


##### Tip

Different types of chargebacks and inquiries can be prevented in specific ways. Learn more aboutpreventing chargebacks and inquiries.


##### Caution

Shopify isn't liable for chargebacks that occur when using the Shopify platform. Shopify isn't involved in the decision making of chargeback outcomes.


### Fraudulent

The chargeback is marked asFraudulentif the cardholder didn’t authorize the charge. This is the most common reason for a chargeback and can happen if the card was stolen.

To deal with a fraudulent charge, you can try tocontact the customerwho placed the order. The customer might have forgotten about the purchase, or the purchase might have been made by a spouse, friend, or family member. If the customer agrees that the charge was justified, then you should tell them to contact their bank and say that they want to drop the chargeback. You should still submit evidence to the credit card company, including the statement where the customer said they would drop the charge.

If you think that the customer is mistaken or not telling the truth, then you should submit the following evidence to the credit card company:

- The date and time that the order was fulfilled
- The billing information that the customer used
- The IP address and country used for the order
- Shipping and tracking information for the order


##### Tip

To examine all of your orders before you fulfill them, then you cancapture payments manually. Capturing an order's payment manually lets you view the fullfraud analysisfor an order before you make the decision to fulfill the order and accept the payment. By reviewing high-risk orders, you can avoid potential chargebacks. Fulfilling high-risk orders can result in a higher number of chargebacks. If you receive a high number of chargebacks, then payment processing will be deactivated and you might be removed from Shopify Payments.

Credit card companies can reverse funds for stolen cards after orders are fulfilled. Shopify helps you to gather evidence for any disputed charges. However, the decision to reverse funds is made by the bank that issued the credit card, not by Shopify. Shopify doesn't cover charge reversals from banks.


### Unrecognized

The chargeback is marked asUnrecognizedwhen the customer doesn’t recognize the merchant name or location on their credit card statement.

To deal with an unrecognized charge, you should try tocontact the customer. Sometimes the customer might have forgotten about the purchase, or the purchase might have been made by a spouse, friend, or family member. If the customer agrees that the charge was justified, then you should tell them to contact their bank and say that they want to drop the chargeback.

You should still submit evidence to the credit card company, including the statement where the customer said they would drop the charge. You could include some of the following pieces of evidence:

- The date and time that you fulfilled the order
- The billing information that the customer used
- The IP address and country used for the order
- Shipping and tracking information for the order


### Duplicate

The chargeback is marked asDuplicatewhen the customer believes that you charged them twice for the same product or service.

If you didn't charge your customer twice, then you shouldtry to get in touch with them. You can explain to them that the two charges were for separate products or services. If the customer agrees that the charge was justified, then you should tell them to contact their bank and say that they want to drop the chargeback.

If the customer doesn't drop the chargeback or inquiry after you talk to them, then you need to submit evidence that the two charges were for separate products or services. You could include some of the following pieces of evidence:

- An explanation of the reason for the two charges
- Receipts that prove that the two charges were for different products or services
- Any communication with the customer where you let them know about the two charges

If you did charge your customer twice for the same product or service, then you have toaccept the chargeback.


### Subscription canceled

The chargeback is marked asSubscription canceledif the customer believes that you charged them for a subscription after it should have been canceled. It can also mean that the customer expected a reminder before each recurring charge but didn’t receive one.

To resolve the chargeback, you shouldget in touch with your customer. It's possible that you can explain the misunderstanding, or come to an agreement with the customer. If you come to an agreement, then you should tell the customer to contact their bank and say that they want to drop the chargeback. You should also send evidence of this conversation to the credit card company. Refer toResolve a chargeback canceled by the customer.

If you think the that customer didn't cancel the subscription before the charge, then you should submit evidence to the credit card company that proves that the customer canceled their subscription after the last charge. You could include some of the following pieces of evidence:

- Your subscription cancellation policy
- Any emails or notifications sent to the customer about their cancellation
- An explanation of when and where the customer was informed of the cancellation policy
- For a digital product or service: an activity log that proves that the customer accessed the product or service after the date when they said they canceled their subscription

If you did charge your customer after they canceled their subscription, then you have toaccept the chargeback.


### Product not received

The chargeback is marked asProduct not receivedif the customer believes that they did not receive the goods or services they purchased.

You shouldtry to get in touch with the customerfirst to figure out the problem. If you can resolve the problem with your customer, then you should tell the customer to contact their bank and say that they want to drop the chargeback. You should also include evidence that the customer agreed to drop the chargeback in the response you send to the credit card company. Refer toResolve a chargeback canceled by the customer.

If you can't resolve the issue with your customer, then you should submit evidence to the credit card company that proves that the customer received the product or service before the chargeback was made. You could include some of the following pieces of evidence:

- The date and time that you fulfilled the order
- The billing information that the customer used
- Shipping and tracking information for the order
- For a digital product or service: an activity log that proves that the customer accessed the product or service


##### Note

Shopify will automatically upload a PDF containing all fulfillment events on your behalf so that you don't need to.


### Product unacceptable

The chargeback is marked asProduct unacceptableif the customer feels that the product was received but was defective, damaged, or not as described.

Contact your customer. If you can resolve the problem with the customer, then you should tell the customer to contact their bank and say that they want to drop the chargeback. You should also send evidence to the credit card company that the customer agreed to drop the charge. Refer toResolve a chargeback canceled by the customer.

If the customer didn't try to return the product or cancel the service before the chargeback was made, or if you provided the customer with a replacement product or service, then send evidence of that as well.

Whether you resolve the issue with the customer or not, you should still send any relevant evidence to the credit card company. You could include some of the following pieces of evidence:

- The date and time that you fulfilled the order
- The billing information that the customer used
- Shipping and tracking information for the order
- Descriptions or pictures of the products from your store that prove that they were as described


### Credit not processed

The chargeback is marked asCredit not processedif the customer informed you that the purchased product was returned or that the transaction with you was canceled, but you have not yet refunded or credited the customer.

Contact your customer. You can't issue a refund after a chargeback has been made, but you might be able to explain the situation or figure out another way to solve the problem. If the customer asked for an inquiry, then you canissue a refund. If you can resolve the problem with the customer, then you should tell the customer to contact their bank and say that they want to drop the chargeback or inquiry. You should also send evidence to the credit card company that the customer agreed to drop the chargeback. Refer toResolve a chargeback canceled by the customer.

If you can't resolve the issue, and you think that the chargeback isn't valid, then you should send evidence to the credit card company that you either gave the customer a refund before the chargeback or inquiry was made, or that the customer was not entitled to a refund. You could include some of the following pieces of evidence:

- Your refund and return policies
- An explanation of when and where the customer was informed of the refund policy
- Any emails or notifications you sent to the customer about the refund
- An explanation of why the customer was not entitled to a refund


### General

A chargeback is marked asGeneralif it doesn't fit into one of the other categories.

To resolve a general chargeback, you should start by trying tocontact the customerso you can figure out what the problem is. If you can solve the problem for the customer, then you should tell the customer to contact their bank and say that they want to cancel the chargeback. You should then request that they provide you with a copy of the chargeback withdrawal letter from their bank. After you have evidence of the customer requesting to cancel the chargeback, you will need to submit this letter as evidence in theChargeback responseform on the order. Refer toResolve a chargeback canceled by the customer.

If the customer doesn't want to drop the chargeback, then you should send evidence to the credit card company that the charge was valid. You could include some of the following pieces of evidence:

- Details about the products that were ordered
- The date and time that the order was fulfilled
- The customer's billing information
- The customer's IP address and country
- Emails or other communication you had with the customer
- USPS/FedEx/UPS or other online tracking or shipping confirmations
- Proof of prior refunds or replacement shipments

### Preventing chargebacks and inquiries

*Source: https://help.shopify.com/en/manual/payments/chargebacks/preventing-chargebacks*


## Preventing chargebacks and inquiries

When you let your customers use credit cards on your store, there is a chance of getting chargebacks or inquiries. You can follow some general steps to prevent some chargebacks and inquiries:

- Investigate suspicious ordersbefore you fulfill them.
- Make sure that your contact information is easy to find on your store.
- Respond to customers quickly when they contact you with any problems.
- Inform customers about yourstore's policies.
- Keep your customers updated throughout the shipping process. Use online tracking and delivery confirmation when you can.

Different types of chargebacks and inquiries can also be prevented in specific ways:

- Make sure that your billing statement text is easily recognizable to your customers. You should use your store's name or domain name, so that the customer can recognize it on their credit card bill. If you're using Shopify Payments, then you canset the billing statement textfrom the Shopify admin.
- Send receipts upon payment to remind your customers what they paid for.
- If you ship physical goods to the United States, the United Kingdom, or Canada, then consider shipping products only for orders that pass anAVS check. You can also contact the customer before shipping to an address that doesn’t pass an AVS check.

- Make sure to edit the billing statement that displays on your customer's credit card bill. You should set it to your store's name or domain so the customer can remember what the purchase was for. If you're using Shopify Payments, then you canset the billing statement textfrom the Shopify admin.

- If a double charge does happen accidentally, then refund the second charge right away and contact your customer to let them know what happened to prevent a chargeback.
- If different products or services in your store are priced similarly but charged separately (therefore making it easier for a customer to misinterpret multiple transactions as a duplicate charge), then make sure that receipts and product descriptions clearly indicate what each product or service is and that charges are made separately, to set appropriate expectations. Consider also including this context in your store policies or FAQ pages, and on order confirmation emails.

- Cancel your customer's subscriptions right away when they ask, and provide them with a confirmation of the cancellation.
- Make it clear on your sign-up page that your customers are agreeing to a recurring charge, and that you send them a reminder before each charge.
- Add a subscription cancellation policy on your store.

- Ship products as soon as possible after you collect payment for an order.
- Estimate shipping and delivery dates as accurately as you can, or provide your customer with tracking information from the shipping company.
- If shipping is delayed, then contact your customer and let them know what's happening with their order.

- Make sure the pictures and descriptions of your products or services are clear and accurate.
- If you’re shipping physical goods, then make sure that you pack and ship your products in a way that protects them from being damaged in transit.
- Respond quickly to your customers and replace defective or damaged products.

- Have a clear return policy, and make it easy to find on your store.
- Make sure you give refunds as soon as possible.

- The suggestions given for the other chargeback reasons can still be helpful.

### Resolving a chargeback or inquiry

*Source: https://help.shopify.com/en/manual/payments/chargebacks/resolve-chargeback*


## Resolving a chargeback or inquiry

You can help to resolve a chargeback or inquiry in the following ways:

- Contact the customer to discuss and resolve their issue directly. They can then contact their bank to cancel the chargeback or inquiry.
- Add additional evidence to prove that the charge is valid.
- Accept the chargeback or inquiry when you agree that the cardholder's complaint is valid.

Even when the customer agrees to drop the chargeback or inquiry, you should still submit evidence to prove that the customer has withdrawn their chargeback or inquiry claim.


##### Note

To manage your chargebacks and inquiries in the Shopify admin, you need to be usingShopify Payments.


##### Caution

Shopify isn't liable for chargebacks that occur when using the Shopify platform. Shopify isn't involved in the decision making of chargeback outcomes.


### Contacting the customer

You can talk to the customer who made the order by phone or email to try to resolve the issue. If your customer agrees that the chargeback or inquiry isn't necessary, then they must contact their bank and ask them to cancel the chargeback or inquiry. You should then request that they provide you with a copy of the chargeback withdrawal letter from their bank. After you have evidence of the customer requesting to cancel the chargeback, you will need to submit this letter as evidence in theChargeback responseform on the order. Refer toResolve a chargeback canceled by the customer.


### Adding additional evidence

After the cardholder's bank makes a chargeback or inquiry, you have a limited time to submit evidence that the charge was valid. The amount of time that you have to submit evidence depends on the credit card company and the reason for the chargeback.

The type of evidence that you should submit depends on thereason that the cardholder asked for a chargeback or inquiry. Keep your evidence relevant and to the point, and consider including the following information:

- Proof of customer authorization
- Service provided
- Item delivery
- Terms of service and refund policy
- Any otherrecommended evidence based on the reason for the chargeback or inquiry

If you're adding any document or images, then make sure you have formatted them clearly so that they can be viewed without zooming or cropping. High-contrast images that can be printed clearly in black and white are recommended as many banks receive chargeback evidence through fax machines. Links aren't recommended to send as evidence.

If you useShopify Payments, then Shopify tools automatically populate available data, which is used to automatically send a response to the credit card company for you on the due date. You canadd additional evidenceto the response before the due date. The due date is 7 to 21 days after the chargeback or inquiry is filed. For "product not received" disputes, Shopify includes AI-generated insights in the evidence submitted to help support your case. You can opt out of including these insights from the evidence submission form. Learn more aboutmanaging chargebacks and inquiries with Shopify Payments.

If your store is closed or paused, and you receive an email about a chargeback, then you need to follow the link in the email to log in and pay for a new plan to reopen the store. After you reopen your store, you can submit the additional evidence for the chargeback. If you don't reopen your store, then only basic transactional information is submitted with the chargeback.

If you're using athird-party payment provider, then you should contact your provider to find out how to send evidence to the credit card company.


### Accepting the chargeback or inquiry

In some cases, you might decide that a chargeback or inquiry is justified. In these cases, you can accept the chargeback or issue a refund to end an inquiry.


#### Accepting a chargeback

If you think that a chargeback is justified, then you can accept a chargeback either by not submitting any evidence or by opening the evidence submission form. The disputed amount is returned to the customer, and you aren't refunded for the chargeback fee.


#### Issuing a refund to end an inquiry

If you think that the reason behind an inquiry is justified, then you canissue a full refundfor the order, as no funds are taken by the credit card company during an inquiry. If you issue a partial refund, then a full chargeback can still occur. If you issue a full refund, then the cardholder can't initiate a chargeback. You should also submit evidence that proves you've refunded the customer.


##### Note

You can't issue a refund after a cardholder initiates a chargeback. If you determine that a refund is warranted for an open chargeback, then the cardholder must first drop the chargeback, and then you can provide a refund. Refer toResolve a chargeback canceled by the customer.


### Resolve a chargeback canceled by the customer

Even when a cardholder has already contacted their bank to cancel the chargeback, the dispute process often involves more than one banking entity, which means that the chargeback can remain active in your Shopify admin. It's extremely important to submit evidence in all chargeback cases, even if your customer says they have canceled the chargeback.

You'll need to get awithdrawal letterfrom the customer, which you'll then submit as evidence to the chargeback to be processed by the appropriate banking entities before the chargeback will completely resolve in your admin.


##### Caution

There is no guarantee that this will be resolved in your favor, which is why it's always important to submit as much evidence as possible for chargebacks.


##### Steps:

- The cardholder will need to request a withdrawal letter from their credit card company, and send it to you. The documentation provided by the customer must meet all of the following requirements:It must be on official bank letterheadIt must display the case numberIt must confirm the original charge date/amountIt must confirm your shop/business nameIt must confirm that the chargeback has been canceledIt must confirm that the funds have been re-debited from the customer's accountIt must confirm that the funds have been returned to you, the merchant
- You need to submit this letter as dispute evidence within theChargeback responsesubmission form on the order.If the deadline to submit chargeback evidence has passed, then refer tolost chargebacks.
- Wait for the banking entities involved to review and update the chargeback on their end. The timeline for this depends on the involved banks' processes and can take up to 30-90 days or sooner.

If your customer agreed to cancel the chargeback in exchange for a refund for the order, then ensure that you keep your customer informed during this time period. Reassure them that you need to wait for this to be officially resolved before you can issue a refund.

After the chargeback is resolved, you can refund the order. Set the expectation with your customer that it normally takes 5-10 business days for the bank to process a refund.


#### Chargeback is listed as Lost or is still under review

If the deadline to submit evidence has passed, then the chargeback status might display asLostorUnder review. When the customer has canceled the chargeback and provided you the chargeback withdrawal documentation, then contact Shopify Support for next steps.

If you're using Shopify Payments, then you can submit evidence up until the due date listed on the chargeback. When the due date has passed, you can't submit further evidence. The result of the chargeback is final and it's not possible to request another review. Learn more aboutchargebacks and disputes with Shopify Payments.


##### Note

Businesses in France using Shopify Payments must wait for the chargeback status to update on its own.

## Fraud prevention

*Source: https://help.shopify.com/en/manual/payments/fraud-prevention*


*This section contains 4 subsection(s)*

### Fraud Control app

*Source: https://help.shopify.com/en/manual/payments/fraud-prevention/fraud-control-app*


## Fraud Control app

The Fraud Control app creates and displays a dashboard in your Shopify admin that displays analytics related to fraud or potential fraud on your store. This dashboard provides details on chargebacks,Shopify Protect, orders canceled due to fraud, and the general level of risk your store is exposed to.

You can install Fraud Control from theShopify App Store. The Fraud Control app doesn't conflict with third-party fraud control applications, and doesn't affect your usage of other fraud apps.

Fraud Control is available to all store plans inlocations where Shopify Payments is available. Some data isn't available unless you useShopify Paymentsas your payment processor.


##### Caution

The Fraud Control app doesn't guarantee coverage against chargebacks. It provides insight into potential fraud, but doesn't actively protect against it. You are solely responsible for any costs that result from chargebacks on your store.


### Fraud Control dashboard

After you install the Fraud Control app, you can view your dashboard by going in your Shopify admin toApps>Fraud Control. The Fraud Control dashboard displays a dashboard with information on your level of risk due to fraud, including the following information:

- Acceptance rate: The percentage of all orders in your chosen date range that are marked as low-risk or medium-risk by Shopify’sfraud analysis.
- High risk orders: The percentage of all orders in your chosen date range that are marked as high-risk by Shopify’sfraud analysis.
- Fraudulent chargebacks: The percentage of all chargebacks in your chosen date range that are marked as fraudulent.
- Shopify Protect protection: The total value of all orders in your chosen date range that are protected from fraudulent chargebacks byShopify Protect. This data is delayed by ten days to allow for fulfillment requirements to be met.
- Shopify Protect coverage: The total value of all orders in your chosen date range that have been disputed and are protected byShopify Protect.
- Orders canceled due to fraud: The total value of all orders in your chosen date range that have been refunded by staff members or apps as a result of fraudulent activity.

If your store doesn't use Shopify Payments, then you have access only to data forAcceptance rate,High risk orders, andOrders canceled due to fraud.

The dashboard also displays whether these values have changed when compared to a selected comparison period.

If you are using Shopify Payments, then you can access your store's chargeback health status. The following levels are based on standards set by credit card companies:

- Good standing: This status indicates that the number of chargebacks in your store is less than 0.4% of the total number of orders. Your store's level of risk is below average.
- At risk: This status indicates that the number of chargebacks in your store is between 0.4% and 0.6% of the total number of orders. Your store's level of risk is average, and might indicate that your store is at risk due to fraudulent activity.
- Elevated risk: This status indicates that the number of chargebacks in your store is more than 0.6% of the total number of orders. Your store's level of risk is higher than average, and might indicate that your store is at more risk than it should be.

To open an expanded view of any of these sections, click the chart icon in the section that you want to review.


#### Filter by date

You can choose the date range that you want information for. The default date range is 30 days.


##### Steps:

- From your Shopify admin, go toApps>Fraud Control.
- Click the date indicator.
- Choose the date range:Click a date range option.Choose a custom date range by selecting a start date and end date.
- ClickApply.

From your Shopify admin, go toApps>Fraud Control.

Click the date indicator.

Choose the date range:

ClickApply.


#### Comparison date range

The comparison date range is displayed next to the date range. The Fraud control app compares your current data to the data from the previous period of the same length.

For example, on May 8, 2023 you selectLast 90 daysas your date range. The data displayed on the dashboard is from February 7, 2023 to May 7, 2023. The comparison date range is the previous 90 days, from November 10, 2022 to February 6, 2023.

The comparison date range is determined by the date range that you select for your data, and can't be changed. However, if you want, you can remove the comparison.


##### Remove comparison date range

- From your Shopify admin, go toApps>Fraud Control.
- Click theComparedate range.
- ClickNo comparison.

From your Shopify admin, go toApps>Fraud Control.

Click theComparedate range.

ClickNo comparison.


### Fraud Control checkout rules

Fraud Control checkout rules allow you to filter and block potentially-fraudulent orders. Based on a set of rules that you define, the app will block checkouts from becoming orders.

Fraud Control checkout rules can help to protect your business in several ways:

- Add extra protection above and beyond what thebuilt-in fraud analysisprovides.
- Create filters for emails.
- Create filters for address attributes.
- Create filters for IP addresses.


##### Note

Fraud Control checkout rules are only available for merchants using Shopify Payments.


##### Set up rules

Rules need to be created carefully to make sure that they block fraud, but avoid blocking legitimate checkouts. These rules don’t guarantee that chargebacks won’t happen or guarantee against chargebacks on the store.


##### Caution

Use caution when setting up rules to ensure that legitimate traffic is not prevented from checking out.


##### Steps:

- From your Shopify admin, go toApps>Fraud Control.
- ClickRules.
- ClickCreate rule.
- On theNew Rulepage, configure your rule in theCheckout conditionssection. Every rule can be made up of one or more checkout conditions. For example, you can use both IP address as well as ZIP code to make a rule that will block orders with those specific conditions.
- TheRule namewill update based on the checkout conditions usedand cannot be edited.
- Once you’ve added all the fields you can clickSave.
- This will automatically enable and activate the rule.
- (Optional) You can add notes or a description of the rule.

From your Shopify admin, go toApps>Fraud Control.

ClickRules.

ClickCreate rule.

On theNew Rulepage, configure your rule in theCheckout conditionssection. Every rule can be made up of one or more checkout conditions. For example, you can use both IP address as well as ZIP code to make a rule that will block orders with those specific conditions.

TheRule namewill update based on the checkout conditions usedand cannot be edited.

Once you’ve added all the fields you can clickSave.

This will automatically enable and activate the rule.

(Optional) You can add notes or a description of the rule.


##### Deleting or deactivating a rule

- From theRulespage click on the checkbox of the rules that you want to deactivate or delete.
- Click on delete or deactivate and this will immediately deactivate or delete the rule.


##### Fraud Control checkout rules FAQ

- Can Fraud Control checkout rules prevent fraud entirely?
- Does a customer know that their order is matching a rule set in Fraud Control?


#### Can Fraud Control checkout rules prevent fraud entirely?

No. Fraud Control can't guarantee that you'll never receive a fraudulent order. It cannot predict whether a checkout could be fraudulent unless it matches a particular rule you create in the app. If possible, review an order'sfraud analysisbefore fulfilling it.


#### Does a customer know that their order is matching a rule set in Fraud Control?

No. Fraud Control doesn't notify customers that their order appears to be fraudulent. In the checkout process a blocked checkout will receive an error that the checkout could not be completed and for the buyer to reach out to the store owner. Blocked checkouts will show in the abandoned checkouts section of your store.


### Shopify Flow

You can use automated actions inShopify Flowto help reduce the time and effort that you spend managing fraudulent activity in your store. From the Fraud Control app page in your Shopify admin, you can install several pre-made Shopify Flow templates:

- Manually capture the payment of high-risk orders: This template stops an order's payment from being automatically captured if the order's risk level isHigh.
- Cancel and restock high-risk orders: This template cancels high-risk orders, returns the ordered items to your inventory, and notifies the customer that their order has been canceled.
- Cancel orders from bad email addresses: This template adds tags to an order and cancels it if the order is placed from an email address that was used for past fraudulent orders.
- Restrict orders from customers to five a day: This template cancels all a customer's orders if they place more than five in a single day.
- Notify your team of a chargeback: This template sends an internal email to staff members if a chargeback is received by your store.
- Get notified of high-risk orders: This template sends an internal email to staff members if a high-risk order is received before the payment is captured.
- Get notified of "return abuse" customers: This template adds tags to an order and sends an internal email to staff members if the order is placed by a customer that has made multiple returns.

If you have experience withcreating workflowsin Shopify Flow, then you can customize these templates to suit your needs, orcreate your own risk management workflow.

### Preventing fraud

*Source: https://help.shopify.com/en/manual/payments/fraud-prevention/preventing-fraud*


## Preventing fraud

Your Shopify store provides you with information and tools to help you review and prevent potential fraudulent activity. For example,Fraud analysisuses machine learning to flag suspicious orders, helping you decide which orders to fulfill. You can also use features such as Shopify Protect, card testing protection, and proxy detection to reduce your exposure to fraud and help you decide if you should cancel and refund an order. If you useShopify Payments, then you have access to additional fraud prevention features such as dynamic 3D Secure checkout and dispute management.

A transaction that isn't authorized by a customer is referred to asfraudulent. A fraudulent transaction can result in achargeback, that can cause you to lose money. Shopify's built-infraud analysisuses machine learning algorithms to help bring suspicious orders to your attention. You can investigate a suspicious order in several ways.

Understanding how to identify and respond to fraudulent transactions is essential for protecting your business. You canreview customer informationsuch as IP addresses, email addresses, and billing information to help determine whether an order is legitimate. You can also adjust yourpayment capture settingsto manually review high-risk orders before processing a payment, giving you more control over which transactions you accept.

If you opt not to fulfill a high-risk order, then you cancancelandrefundthe order.


##### Tip

To see more videos, visit ourYouTube channel.


### Fraud prevention tools in Shopify

Review the following table to learn more about various fraud prevention features and tools in Shopify. You can use them to reduce fraud and its impact on your store.


### Reviewing customer information

Shopify’s fraud analysis lets you review customer details and provides information about potentially suspicious information on your orders. The following are customer details you can review to help you decide when an order is suspicious and should be cancelled.


#### Verify the internet protocol (IP) address

The IP address that an order was placed from can indicate potential fraud. Review the following considerations when reviewing the customer’s IP address:

- Is the customer's IP address located in a different general area from where they claim to be?
- Is the IP address for a web hosting company?
- Is the IP address a proxy service IP address?

If any of these statements are true, then you need to contact the customer to verify the authenticity of the order.

You can use the following free tools to quickly determine the geographical location, internet service provider (ISP), and other information about a specific IP address:

- http://www.whatismyip.com/ip-tools/ip-address-lookup
- http://www.ip2location.com
- http://www.infosniper.net

You can find the IP address that's associated with the order in thefraud analysissection of the order detail page.


#### Call the phone number on the order

Calling the customer is always a good idea. You can also use a service such as411.comto make sure the phone number is located in the same area code as the billing address. Fraudulent customers often use invalid phone numbers. If someone answers the phone, then ask them some simple questions about their order and consider how they respond. Do they know the addresses, phone number, email, and name they used? Are they struggling to give you simple pieces of information?


#### Search for the email address

Searching for the email address on Google or another search engine can help you determine whether the email address was used in documented fraud attempts. You might also be able to find social media posts or other information that ties the customer to the email address.


### Reviewing shipping details

Shopify's fraud analysis tools highlight any issues with an order's shipping details that could be potential fraud. The following are shipping details you can review to help you decide when an order is suspicious and should be cancelled.


#### Billing and shipping addresses

Bad actors can provide a shipping address that doesn't match the billing address. You can useGoogle Mapsto map out addresses and visualize the distance between them. If the distance between two addresses is significant (different continents, for example), then the order is potentially fraudulent. Keep in mind that legitimate shoppers sending a gift or buying on behalf of someone else might have different addresses.


#### Multiple orders using different billing addresses for the same shipping address

If there are multiple orders with different billing addresses located in different states, with different names, but sharing the same shipping destination, then this can be a sign of fraudulent orders. Carefully review the order details, and contact the customers using the information provided at checkout.


### Adjusting your payment capture settings


##### Tip

When you useShopify Payments, you aren't charged third-party transaction fees for orders that are processed through Shopify Payments, Shop Pay, Shop Pay Installments, and Paypal Express. Learn more about determining youreligibility for Shopify Payments.

Transaction feesare charged for all processed payments made through a third-party payment provider, and aren't returned to you when you issue a refund. You can change your payment capture settings to prevent automatic payment capture for certain orders and reduce the potential impact of the transaction fees for fraudulent orders to your business.

Review the following alternatives to automatically capturing payments:

- Adjusting yourPayment capturesettingsto capture payments manually.
- Using amanual payment method, such as a bank deposit or cash on delivery (COD).

Manually capturing payments adds an additional step in your order fulfillment workflow, but gives you greater control over capturing payment for specific orders. You can assess the potential cost of transaction fees and the time it adds to your fulfillment workflow to determine what is right for your business.

## Getting paid

*Source: https://help.shopify.com/en/manual/payments/getting-paid*


## Getting paid

All Shopify-supported payment methods rely on third-party providers to process your transactions. These providers might charge extra fees, as well as enforce rules about what products you can sell using their service. When you set up a payment method, check with the company providing the service to make sure you understand their rules and fees.


### How you get paid

When you set up a payment provider to accept credit card payments, eachpayment must be processed, so there is usually a delay between when the customer pays for their order and when you receive the payment. After the payment is processed, the purchase amount will be transferred to your merchant account.

Other payment providers, such asPayPal Express Checkout, will have their own ways of getting funds from your customer to you. Check with the service you're using to find out how they will pay you. You can acceptmanual paymentsoutside of your online checkout, such as money orders or bank transfers. Unless you activate Shopify Payments as your payment provider, you'll be charged third-party transaction fees for all orders that aren't brokered financially by Shopify. This includes all orders that go through Shopify's checkout system.

If your store has Shopify Payments activated, then you receive payments through Shopify Payouts when a customer pays using Shopify Payments and specific accelerated checkouts. If customers pay using third-party payment gateways, then your payout information isn't displayed in your Shopify admin.


### How often you get paid

If you use Shopify Payments, then you can check yourpay periodto view when you receive payouts from credit card orders. Other payment providers have their own rules on when you receive payouts for credit card orders. Check with your provider to find out how often you will be paid.

After the payout is sent, it might not be received by your bank right away. It can take a few days after the payout is sent for it to be deposited into your bank account. Check with your bank if you find your payouts are being delayed.

If you change banks or if your bank account details change, then you can update the information in your Shopify Payments settings. Learn more aboutediting your bank account information.


##### Note

Payouts aren't sent on bank holidays.


#### Shop Pay Installments


##### Note

To streamline your payout process, Shop Pay Installments payouts might be included with your Shopify Payments payouts. This feature is currently in early access so isn't available to all merchants. Learn more aboutShop Pay Installments payouts with Shopify Payments.

After you'vecaptured the paymentfor an order placed using Shop Pay Installments, you'll receive full payment for your order within 1 to 3 business days, excludingthe fee incurred for using Shop Pay Installments. The Shop Pay Installments fee includes the standard Shopify Payments credit card rate. You don't have to collect payments from your customers.

You get paid by Affirm and your payouts are sent to the same bank account that you use for Shopify Payments. Custom payout schedules don't affect Shop Pay Installments payouts.

Learn more aboutShop Pay Installments.


### How much you get paid

You can be charged several third-party transaction fees for online transactions. For credit card transactions, the issuer, the acquirer, and the credit card company all charge a small fee for using their services.

You aren't charged third-party transaction fees for orders processed throughShopify Payments. You paycredit card processing fees, depending on your Shopify subscription plan. If you're using a third-party payment provider with Shopify, then you're charged a third-party transaction fee.


### How a credit card payment gets processed

When a customer pays for their online order using a credit card, the payment has to be processed before the funds are added to your merchant account. Credit card processing is done for you by your payment provider. This process has the following stages:

- Authorization
- Capture
- Clearing
- Funding


#### Authorization

The customer uses their credit card to pay for the order on your store. The payment provider you've set up checks with the issuer to make sure the credit card is valid. If the card is valid and has enough funds, then the issuer authorizes the payment. No funds are transferred at this stage.


#### Capture

After the payment is authorized, the payment has to be captured. When a payment is captured, details about the payment are sent to the acquirer.


#### Clearing

The acquirer reviews the payment details, and then requests the necessary funds from the company that processes the customer's credit card.

The credit card company sends the transaction information to the issuer. The issuer subtracts a small fee from the total transaction amount, and then sends the remaining amount back to the credit card company. The card company subtracts their fee, and then sends the remaining amount to the acquirer.


#### Funding

The acquirer subtracts a small fee from the amount, and then transfers the final amount to your merchant account.

## Manual payment methods

*Source: https://help.shopify.com/en/manual/payments/manual-payments*


*This section contains 2 subsection(s)*

### Email money transfers

*Source: https://help.shopify.com/en/manual/payments/manual-payments/email-money-transfers*


## Email money transfers


##### Note

mail money transfers are available only to merchants in Canada.

If your store is in Canada, then you can let your customers pay with anemail money transferinstead of with a credit card. Canadian customers can use an email money transfer service likeInteracto securely pay for their order.

At checkout, you give the customer your email address and a secret question and answer that they use as a password for the money transfer. When your customer makes the email money transfer, they need to enter the secret question and answer. Then, you enter the secret answer when you accept the money transfer.

The customer goes to their online banking account and sends you the email money transfer. Then, you get an email with instructions on how to transfer the money to your account. After you accept the transfer, you canmark the order as paidin the Shopify admin.


### Set up email money transfers

- From your Shopify admin, go toSettings>Payments.
- UnderManual payment methods, selectCreate custom payment methodfrom theManual payment methodsdrop-down menu.
- InCustom payment method name, enter a name for the payment method.
- InAdditional details, enter any information that you want shown next to this method at checkout. For example, the email address that you want the customer to send the money to and the secret question and answer that you want them to use.
- InPayment instructions, enter the instructions that you want the customer to see on the order confirmation page. Include the email address that you want the customer to send the money to and the secret question and answer that you want them to use.
- ClickActivate.

From your Shopify admin, go toSettings>Payments.

UnderManual payment methods, selectCreate custom payment methodfrom theManual payment methodsdrop-down menu.

InCustom payment method name, enter a name for the payment method.

InAdditional details, enter any information that you want shown next to this method at checkout. For example, the email address that you want the customer to send the money to and the secret question and answer that you want them to use.

InPayment instructions, enter the instructions that you want the customer to see on the order confirmation page. Include the email address that you want the customer to send the money to and the secret question and answer that you want them to use.

ClickActivate.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- UnderManual payment methods, selectCreate custom payment methodfrom theManual payment methodsdrop-down menu.
- InCustom payment method name, enter a name for the payment method.
- InAdditional details, enter any information that you want shown next to this method at checkout. For example, the email address that you want the customer to send the money to and the secret question and answer that you want them to use.
- InPayment instructions, enter the instructions that you want the customer to see on the order confirmation page. Include the email address that you want the customer to send the money to and the secret question and answer that you want them to use.
- ClickActivate.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

UnderManual payment methods, selectCreate custom payment methodfrom theManual payment methodsdrop-down menu.

InCustom payment method name, enter a name for the payment method.

InAdditional details, enter any information that you want shown next to this method at checkout. For example, the email address that you want the customer to send the money to and the secret question and answer that you want them to use.

InPayment instructions, enter the instructions that you want the customer to see on the order confirmation page. Include the email address that you want the customer to send the money to and the secret question and answer that you want them to use.

ClickActivate.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- UnderManual payment methods, selectCreate custom payment methodfrom theManual payment methodsdrop-down menu.
- InCustom payment method name, enter a name for the payment method.
- InAdditional details, enter any information that you want shown next to this method at checkout. For example, the email address that you want the customer to send the money to and the secret question and answer that you want them to use.
- InPayment instructions, enter the instructions that you want the customer to see on the order confirmation page. Include the email address that you want the customer to send the money to and the secret question and answer that you want them to use.
- ClickActivate.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

UnderManual payment methods, selectCreate custom payment methodfrom theManual payment methodsdrop-down menu.

InCustom payment method name, enter a name for the payment method.

InAdditional details, enter any information that you want shown next to this method at checkout. For example, the email address that you want the customer to send the money to and the secret question and answer that you want them to use.

InPayment instructions, enter the instructions that you want the customer to see on the order confirmation page. Include the email address that you want the customer to send the money to and the secret question and answer that you want them to use.

ClickActivate.

When your customers are checking out on your store, they see the name of your payment method and the instructions to complete the email money transfer.

### Charges on your Shopify bills

*Source: https://help.shopify.com/en/manual/your-account/manage-billing/billing-charges*


*This section contains 6 subsection(s)*

## Collecting and recording partial payments

*Source: https://help.shopify.com/en/manual/payments/partial-payments*


## Collecting and recording partial payments


##### Plan requirement

This feature is available to stores on the Shopify Plus plan.

You can collect and record multiple partial payments for orders with payment terms in your Shopify admin. With partial payments you can offer flexible payment options to your customers, let your customers pay with multiple payment methods on a single order, and collect deposits or upfront payments. You can collect or record partial payments using the following payment methods:

- vaulted credit card(for B2B customers)
- new credit card
- manual payment, such as a bank deposit

When you collect or record a partial payment, you can choose whether to collect a fixed amount or a percentage-based amount. After you record a partial payment for an order, the order status changes toPartially paidand the payment is reflected for your customer in their customer account.

If you create a draft order withpayment terms, then it's eligible for partial payments. You don't need to specify the expected payment method when creating a draft order. You can specify the payment method when recording the payment on the order.


### Collect a partial payment using a vaulted credit card

If you use B2B, then you can collect a partial payment usingvaulted credit cardsassociated with company locations.


##### Steps:

- From your Shopify admin, go toOrders.
- Click the order that you want to collect a partial payment for.
- ClickCollect payment, and then select the vaulted credit card that you want to charge.
- In theAmountsection, selectFixed amountorPercentage, and then enter the amount that you want to charge your customer.
- ClickCharge.

From your Shopify admin, go toOrders.

Click the order that you want to collect a partial payment for.

ClickCollect payment, and then select the vaulted credit card that you want to charge.

In theAmountsection, selectFixed amountorPercentage, and then enter the amount that you want to charge your customer.

ClickCharge.


### Collect a partial payment using a new credit card

- From your Shopify admin, go toOrders.
- Click the order that you want to collect a partial payment for.
- ClickCollect payment>Enter credit card.
- In theAmountsection, selectFixed amountorPercentage, and then enter the amount that you want to charge your customer.
- In theCard numbersection, enter the credit card details.
- In theBilling addressenter the billing details or selectSame as shipping address.
- ClickCharge.

From your Shopify admin, go toOrders.

Click the order that you want to collect a partial payment for.

ClickCollect payment>Enter credit card.

In theAmountsection, selectFixed amountorPercentage, and then enter the amount that you want to charge your customer.

In theCard numbersection, enter the credit card details.

In theBilling addressenter the billing details or selectSame as shipping address.

ClickCharge.


### Record a manual partial payment

You can record a manual partial payment, such as a bank deposit or cash on delivery. Manual payments aren't captured by Shopify.

If you havemanual payment methodsconfigured, then you can select the payment method that you want to record for the partial payment.


##### Steps:

- From your Shopify admin, go toOrders.
- Click the order that you want to record a partial payment for.
- ClickCollect payment>Record payment.
- In theAmountsection, selectFixed amountorPercentage, and then enter the amount that you charged your customer.
- In theMethodsection, select a manual payment method that you want to record for the partial payment.
- ClickRecord payment.

From your Shopify admin, go toOrders.

Click the order that you want to record a partial payment for.

ClickCollect payment>Record payment.

In theAmountsection, selectFixed amountorPercentage, and then enter the amount that you charged your customer.

In theMethodsection, select a manual payment method that you want to record for the partial payment.

ClickRecord payment.

## Payment authorization and capture

*Source: https://help.shopify.com/en/manual/payments/payment-authorization*


## Payment authorization and capture

When payment is captured, your customer is charged. By default, credit card payments and some additional methods of payment are captured automatically, but if it suits your business better, then you can change your store setting to capture payments manually.

In thecredit card payment process, payments are authorized and then they must be captured within anauthorization period. Capturing a payment sends credit card information to the customer’s bank for processing.

Additional payment methodsare processed differently than credit cards, but many providers support manual and automatic payment capture. If your store is set up to capture payments manually, but you add an additional payment provider that doesn't support manual payments, then payments on orders processed by that provider are captured automatically, not manually.

If you use Shopify Payments, another credit card payment provider, or providers for additional payment methods, then you need to decide how to capture payment from your customers. Payments can be captured in the following ways:

- Automatically at checkout: Payment is captured at the time of sale or, in the case of additional payment methods, when the provider completes payment processing. Automatic payment capture at checkout is the default setting. This option saves you time when processing orders and is used by most merchants.
- Automatically when order is fulfilled: Payment isAuthorizedat checkout and is automatically captured when the entire order is fulfilled before the payment authorization period expires. If you need to capture payment before the authorization expires or at an earlier time, then you cancapture the payment manually. You can also set a notification email to warn you 1 day before an authorization expires.
- Automatically capture per fulfillment (Shopify Plus plan only): Payment isAuthorizedat checkout and payment is automatically captured when line items are fulfilled. This payment capture method is available instead ofAutomatically when order is fulfilled. If you need to capture payment before the authorization expires or at an earlier time, then you cancapture the payment manually. You can also set a notification email to warn you 1 day before an authorization expires.
- Manually: When an order's payment status isAuthorized, you need tocapture paymentbefore you're paid for the order. Credit card payments must be captured within the authorization period. Capturing payment manually adds a delay and an extra step to your order processing workflow. You might set up manual payment for the following reasons:Reviewing thefraud analysisof an order before deciding to capture the transaction or cancel the order.Complying with an accounting standard that requires capturing payment upon fulfillment.Complying with a local regulation that prescribes online merchants must offer at least one payment method that allows your customer to pay for the order upon delivery.Capturingmultiple paymentsusing a supported payment provider.Using a third-party app that automatically captures payment. Using an automatic payment capture setting in Shopify and a third-party app for automatically capturing payment can lead to potential conflicts and unexpected behavior.


##### Caution

Payment capture settings apply only to orders that are placed in your online store. POS orders aren't affected.


### What is a credit card authorization period?

All credit card payment providers have an authorization period to allow a charge to be made to a customer's credit card. Theauthorization processfirst checks that the credit card is valid, and then that the card has enough funds on it for the transaction.

The authorization period ends after a certain amount of time. The length of the authorization period depends on your credit card payment provider. You need to capture a payment within the authorization period to collect money for your order.

Shopify Paymentsprovides an authorization period of 7 days.


##### Note

When you capture a payment made in a foreign currency, the amount is converted using the current conversion rate andnotthe rate at the time of authorization. The amount that is authorized is the maximum amount that you can capture.Manually capturing a credit card paymentcreates a time gap between when the credit card was authorized and when the payment is captured. This means that you might lose money depending on currency fluctuations.


#### Authorization holds on customer bank statements

When a payment is authorized, the customer's bank might display a pending charge or hold on their account. This hold might display on the customer's bank statement up to 30 days after the original authorization, even if the payment was captured or the order was canceled. The timing depends on the customer's bank and card issuer.

If a customer asks about an unexpected charge and you've confirmed that they have a previous order with your store, then you can explain that this is a temporary authorization hold that their bank will release.


#### Extended authorization periods


##### Plan requirement

Extended authorization periods are available only to stores on the Shopify Plus plan that use Shopify Payments.

Merchants that use the Shopify Plus plan have extended authorization periods when certain credit cards are used at checkout.

Extended authorization periods differ depending on the issuing bank of a credit card. Some cards might not support extended authorization periods, so you should monitor yourOrderspage for expiring authorizations.

When you manually capture a payment after the standard 7 day period, then a 1.75% charge applies to the transaction in addition tostandard credit card fees.

If you have a payment that wasn't captured within 7 days and you don't want to incur this fee, then cancel the order andcreate a new one. The authorization expiry date displays on theOrderspage.


##### Caution

To avoid extra charges, ensure that you capture payments within 7 days. Authorization periods and third-party transaction fees are subject to change.


### Set up automatic payment capture at checkout

Automatic payment capture at checkout is activated by default for new stores. If you're capturing payment manually but want to change the setting for your store, then you can activate automatic payment capture.

When automatic payment capture at checkout is activated, customers that pay with credit cards are automatically charged at the time of sale, and customers that pay with some additional payment methods are charged when the provider completes processing.


##### Note

If you allow customers to purchase a product that isn't available, then you need to refund the order.


##### Note

If you use a third-party app that automatically captures payments, thenset up manual payment capturein your Shopify admin. Using an automatic payment capture setting in Shopify and a third-party app for automatically capturing payment can lead to potential conflicts and unexpected behavior.


##### Steps:

- From your Shopify admin, go toSettings>Payments.
- In thePayment capture methodsection, selectAutomatically at checkout.
- ClickSave.

From your Shopify admin, go toSettings>Payments.

In thePayment capture methodsection, selectAutomatically at checkout.

ClickSave.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- In thePayment capture methodsection, selectAutomatically at checkout*.
- TapSave.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

In thePayment capture methodsection, selectAutomatically at checkout*.

TapSave.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- In thePayment capture methodsection, selectAutomatically at checkout*.
- Tap✓.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

In thePayment capture methodsection, selectAutomatically at checkout*.

Tap✓.


### Set up automatic payment capture at fulfillment

When automatic payment capture at fulfillment is activated, the payment for the order isAuthorizedat checkout. Payment is captured automatically when the entire order is fulfilled within theauthorization period. Automatic capture at fulfillment only applies to orders placed after the feature is activated. Any orders that are already in progress won't have automatic capture at fulfillment.

If you need to capture payment before the authorization expires or at an earlier time, then you cancapture the payment manually.


##### Note

If you use a third-party app that automatically captures payments, thenset up manual payment capturein your Shopify admin. Using an automatic payment capture setting in Shopify and a third-party app for automatically capturing payment can lead to potential conflicts and unexpected behavior.


#### Limitations

Automatic capture at fulfillment has the following limitations:

- Payment can only be captured within the authorization period.
- The entire order must be fulfilled for automatic capture. Partially fulfilled orders won't be captured.
- Your payment provider must support authorization periods.
- Orders and draft orders with B2B customers or from theB2B checkoutmust be manually captured when they don't have a valid authorization and 'due on fulfillment' payment terms.
- This feature isn't compatible with fulfillment apps that require a paid order status before starting the fulfillment process.


##### Steps:

- From your Shopify admin, go toSettings>Payments.
- In thePayment capture methodsection, selectAutomatically when the entire order is fulfilled.
- Optional: To have a message about the expiration of payment authorization sent to your Shopify account email address, selectSend a warning 1 day before an authorization expires.
- ClickSave.

From your Shopify admin, go toSettings>Payments.

In thePayment capture methodsection, selectAutomatically when the entire order is fulfilled.

Optional: To have a message about the expiration of payment authorization sent to your Shopify account email address, selectSend a warning 1 day before an authorization expires.

ClickSave.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- In thePayment capture methodsection, selectAutomatically when the entire order is fulfilled.
- Optional: To have a message about the expiration of payment authorization sent to your Shopify account email address, selectSend a warning 1 day before an authorization expires.
- TapSave.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

In thePayment capture methodsection, selectAutomatically when the entire order is fulfilled.

Optional: To have a message about the expiration of payment authorization sent to your Shopify account email address, selectSend a warning 1 day before an authorization expires.

TapSave.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- In thePayment capture methodsection, selectAutomatically when the entire order is fulfilled.
- Optional: To have a message about the expiration of payment authorization sent to your Shopify account email address, selectSend a warning 1 day before an authorization expires.
- Tap✓.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

In thePayment capture methodsection, selectAutomatically when the entire order is fulfilled.

Optional: To have a message about the expiration of payment authorization sent to your Shopify account email address, selectSend a warning 1 day before an authorization expires.

Tap✓.


### Set up automatic payment capture per fulfillment


##### Plan requirement

Automatic capture per fulfillment is available only on the Shopify Plus plan.

When automatic payment capture per fulfillment is activated, payment for the order isAuthorizedat checkout.

Payment is captured automatically for line items and applicable taxes when they're fulfilled within theauthorization period. Any remaining payment amount, such as shipping, fees, and duties, are automatically captured when the entire order is fulfilled within the authorization period. Automatic payment capture per fulfillment only applies to orders placed after the feature is activated.

If you need to capture payment before the authorization expires or at an earlier time, then you cancapture the payment manually.


##### Note

If you use a third-party app that automatically captures payments, thenset up manual payment capturein your Shopify admin. Using an automatic payment capture setting in Shopify and a third-party app for automatically capturing payment can lead to potential conflicts and unexpected behavior.


#### Limitations and requirements

Automatic capture per fulfillment has the following limitations:

- Payment can only be captured within the authorization period.
- Your payment provider must support authorization periods and multiple captures of an authorization.
- Payment is due when the entire order is fulfilled instead of per fulfillment in the following scenarios:You've addedDue on fulfillmentpayment terms to an order.The order was placed by a B2B company withlocation payment termsset toDue on fulfillment.
- Orders created from B2B checkout withoutDue on fulfillmentpayment terms must be manually captured.
- Automatic capture per fulfillment isn't compatible with fulfillment apps that require a paid order status before starting the fulfillment process.
- Not all payment methods supportcapturing multiple partial payments. If capturing multiple partial payments isn't supported, then payment for the entire order will be captured at the first fulfillment.
- Discounts for capture per fulfillment are applied in the following ways:Item level discounts are already included in the item's subtotal and are accounted for in each fulfillment.Order level discounts are deducted from the order total, and evenly spread across each fulfillment.Shipping discounts are captured during the final fulfillment.

The automation for capture per fulfillment is removed in the following use scenarios:

- fulfillment is cancelled
- payment is manually captured
- an item is returned
- the order is partially or fully refunded


##### Steps:

- From your Shopify admin, go toSettings>Payments.
- In thePayment capture methodsection, selectAutomatically when fulfilling.
- SelectCapture payment per fulfillment.
- Optional: To have a message about the expiration of payment authorization sent to your Shopify account email address, selectSend a warning 1 day before an authorization expires.
- ClickSave.

From your Shopify admin, go toSettings>Payments.

In thePayment capture methodsection, selectAutomatically when fulfilling.

SelectCapture payment per fulfillment.

Optional: To have a message about the expiration of payment authorization sent to your Shopify account email address, selectSend a warning 1 day before an authorization expires.

ClickSave.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- In thePayment capture methodsection, selectAutomatically when fulfilling.
- SelectCapture payment per fulfillment.
- Optional: To have a message about the expiration of payment authorization sent to your Shopify account email address, selectSend a warning 1 day before an authorization expires.
- TapSave.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

In thePayment capture methodsection, selectAutomatically when fulfilling.

SelectCapture payment per fulfillment.

Optional: To have a message about the expiration of payment authorization sent to your Shopify account email address, selectSend a warning 1 day before an authorization expires.

TapSave.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- In thePayment capture methodsection, selectAutomatically when fulfilling.
- SelectCapture payment per fulfillment.
- Optional: To have a message about the expiration of payment authorization sent to your Shopify account email address, selectSend a warning 1 day before an authorization expires.
- Tap✓.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

In thePayment capture methodsection, selectAutomatically when fulfilling.

SelectCapture payment per fulfillment.

Optional: To have a message about the expiration of payment authorization sent to your Shopify account email address, selectSend a warning 1 day before an authorization expires.

Tap✓.


### Set up manual payment capture

When manual payment capture is activated, customers that pay for orders in your online store with credit cards and some additional payment methods aren't automatically charged at the time of sale. To get paid, you need tocapture payment manuallywithin the authorization period.

You can manually capture the full amount for the order, or apartial payment. You can capturemultiple partial paymentswhen you use a third-party payment provider that supports that functionality, or you're on Shopify Plus.

Activate manual payment capture if it suits your business better than automatic payment capture.


##### Caution

You need to capture payment for an order before the authorization period ends to receive any money from that order.


##### Steps:

- From your Shopify admin, go toSettings>Payments.
- In thePayment capture methodsection, selectManually.
- Optional: If you use Shopify Payments and you want to receive emails before the authorization period for each order ends, then selectSend a warning 1 day before an authorization expires. If you select this option but you don't use Shopify Payments, then you don't receive warning emails.
- ClickSave.

From your Shopify admin, go toSettings>Payments.

In thePayment capture methodsection, selectManually.

Optional: If you use Shopify Payments and you want to receive emails before the authorization period for each order ends, then selectSend a warning 1 day before an authorization expires. If you select this option but you don't use Shopify Payments, then you don't receive warning emails.

ClickSave.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- In thePayment capture methodsection, selectManually.
- Optional: If you use Shopify Payments and you want to receive emails before the authorization period for each order ends, then selectSend a warning 1 day before an authorization expires. If you select this option but you don't use Shopify Payments, then you don't receive warning emails.
- TapSave.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

In thePayment capture methodsection, selectManually.

Optional: If you use Shopify Payments and you want to receive emails before the authorization period for each order ends, then selectSend a warning 1 day before an authorization expires. If you select this option but you don't use Shopify Payments, then you don't receive warning emails.

TapSave.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- In thePayment capture methodsection, selectManually.
- Optional: If you use Shopify Payments and you want to receive emails before the authorization period for each order ends, then selectSend a warning 1 day before an authorization expires. If you select this option but you don't use Shopify Payments, then you don't receive warning emails.
- Tap✓.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

In thePayment capture methodsection, selectManually.

Optional: If you use Shopify Payments and you want to receive emails before the authorization period for each order ends, then selectSend a warning 1 day before an authorization expires. If you select this option but you don't use Shopify Payments, then you don't receive warning emails.

Tap✓.

## PayPal Express Checkout

*Source: https://help.shopify.com/en/manual/payments/paypal*


*This section contains 8 subsection(s)*

### Troubleshooting common PayPal Express Checkout issues on Shopify

*Source: https://help.shopify.com/en/manual/payments/paypal/common-issues*


## Troubleshooting common PayPal Express Checkout issues on Shopify

When integrating PayPal with your Shopify store, several common errors can occur. Understanding these issues and their solutions can help ensure a smooth payment process for your customers.


### Unable to complete activation

To activate Paypal, your store's country must match the one specified in your PayPal account settings. You can update your store's country from theGeneralsettings page in your Shopify admin.


### Gateway error: Too many requests

If you receive an error indicatingtoo many requests for operation, then it suggests that an excessive number of requests have been sent to PayPal within a short timeframe, potentially triggering a temporary suspension of your account for 24 hours. To resolve this, reach out toPayPal supportfor assistance.


```
too many requests for operation
```


### Invalid vendor account (PayFlow Pro)

Encountering an error related to aninvalid vendor accountduring PayPal setup might indicate missing or incorrect credentials. Ensure that you generate the necessaryPayflow credentialsin your PayPal account and enter them correctly in thePayment providerspage of your Shopify admin. The mandatory fields includeVendor/Merchant Login,Password, andPartner.


```
invalid vendor account
```


### Payment already processed for InvoiceID

This error typically occurs when the same PayPal account is linked to multiple Shopify stores, leading to duplicate order IDs. To address this issue, you need to modify your order ID format by incorporating aprefix or suffixto ensure uniqueness.


### Payment is pending

If you receive an error indicatingpayment is pending, then it suggests that the payment was sent to an unverified PayPal account at the time of order creation. You need to verify your account email address, after which it could take up to two business days for the payment to be deposited. Before you mark the order as paid, you should confirm that you've received payment. Refer to the instructions provided on thePayPal help centerfor more information on how to confirm your email address.


```
payment is pending
```


### PayPal account type requirement

To use PayPal on your store, the PayPal account must be a professional business account. If you have a personal account, then you can upgrade to a business account by following the instructions providedon the PayPal help center.


### Refund permission error

If you encounter an error statingUnable to refund: You don't have permissions to make this API call, then it could signify a connectivity issue between PayPal and Shopify. To address this, complete the following steps:


```
Unable to refund: You don't have permissions to make this API call
```

- Log in to your PayPal account to grant Shopify the required access.
- Deactivate and reactivate PayPal in yourPayment providers settingsto re-establish the connection.
- If required, orders received during the downtime might require manual refunds through your PayPal account until the connection is restored.

### PayPal Express Checkout customer experience

*Source: https://help.shopify.com/en/manual/payments/paypal/customer-experience*


## PayPal Express Checkout customer experience

PayPal Express Checkout is an accelerated checkout that keeps customers on your site while placing an order on your store, helping optimize your online checkout. PayPal Express Checkout allows customers to save their payment details for future purchases, providing them with a faster checkout process.


### Understand how PayPal Express Checkout works

To pay for an order using PayPal Express Checkout, a customer goes through the following steps:

- When a customer visits your online store and adds items to their cart, they can opt to use PayPal Express Checkout.
- Customers proceed by logging into their PayPal accounts to review and confirm their purchases.
- After logging in, customers finalize their transactions securely.


##### Note

Buyer credit is available only for your customers with PayPal accounts based in the United States or the United Kingdom. There's no additional setup required to activate buyer credit for your customers.


### Address handling in PayPal Express Checkout

PayPal automatically fills the billing address fields with the customer's shipping address during checkout. Customers can edit this information by clickingChange....

Shopify sends only one address to PayPal, typically the shipping address. This setup is unchangeable because there's no way for Shopify to know ahead of time whether the customer has a PayPal account. As a result, Shopify can't send the billing address, such as when the customer is paying with a credit card instead.

When using PayPal Express Checkout as an accelerated checkout payment solution, your customers billing address might be missing when they select pickup in store.


##### Tip

Shopify Plus stores can work with a developer or Shopify Partner to make advanced customizations to their checkout.


### Activating guest payments

By default, PayPal Express Checkout prompts customers to log in or create a PayPal account. However, in certain regions, you can activate guest payments to allow customers to pay with their credit cards without a PayPal account. To activate this feature, link your credit card to your PayPal business account and then adjust the settings in your PayPal account accordingly. Learn more aboutsetting up guest payments on your checkout pageat PayPal. To confirm whether you can activate guest payments in a certain country or region, contact the PayPal support team.


### Requiring phone numbers for PayPal Express Checkout orders

When using PayPal Express Checkout and relying on customer contact details, you might notice that the phone number field is missing from Shopify's order details page. If you choose to make the phone number a required field in PayPal, then you should ensure that the required fields inShopify Checkoutmatch those in PayPal to avoid connection errors.

While requesting a phone number can improve communication, it might also discourage some customers from completing their purchases. If the phone number isn't essential for your business operations, then you might want to consider making it an optional field to facilitate a seamless checkout process.

To require customer phone numbers through your PayPal account settings, you must have a PayPal business account. You can adjust this setting by logging into your PayPal account and configuring the phone number requirement accordingly.


##### Steps:

- Log in to your PayPal account atpaypal.com.
- Click the gear icon and selectAccount Settings.
- ClickWebsite payments.
- BesideWebsite preferences, clickUpdate.
- InContact telephone number, choose an option forContact telephone:On (Optional Field): Adds the phone number field without making it mandatory.On (Required Field): Makes the phone number mandatory during checkout.Off: Removes the phone number field entirely.

### PayPal multiple currencies

*Source: https://help.shopify.com/en/manual/payments/paypal/multicurrency*


## PayPal multiple currencies

When you sell inmultiple currencies through Shopify Payments, you can accept payments in various currencies using PayPal. This feature allows customers to pay for their orders using their preferred currency, with both PayPal and Shopify Checkouts displaying the transaction in the customer's selected currency. Refunds are also processed in the customer's currency.

For a complete list of currencies accepted by PayPal, refer tomulti-currency support list.


### Understanding multi-currency order processing

By default, for each multi-currency order paid through PayPal, you need to review and accept the payment manually before marking the order as paid and ready to ship. Payment receipts from PayPal provide detailed information on exchange rates and associated fees.

If you decide to decline an order, then the customer can't checkout and they receive an error stating that you don't accept their currency. In your PayPal settings, you can selectaccept all orders automaticallyto avoid having to review each order manually.

If your PayPal settings are configured to automatically decline all multi-currency orders, then customers attempting to make purchases in unsupported currencies will receive an error message. However, you aren't be notified of these failed transactions.


### Configuring multi-currency settings in PayPal

In your PayPal settings, you can choose from the following options to customize how multi-currency orders are handled:

- Accept all orders automatically
- Review and accept or decline each order manually
- Decline all multi-currency orders

For more information about changing your settings in PayPal, refer toHow to accept foreign payments with your PayPal Business accounts.

### PayPal Express Checkout for India

*Source: https://help.shopify.com/en/manual/payments/paypal/paypal-india*


## PayPal Express Checkout for India

In India, you can add PayPal Express Checkout as an option in the payment method step during the checkout process. The PayPal integration supports purchases made in United States Dollars (USD).


##### Note

Merchants using PayPal Express Checkout can't receive domestic INR payments from other PayPal users.


### Set up your account

To use the PayPal Express Checkout, you need tosign up for a new account with PayPal. If you don't have a PayPal account with the email address you used to set up your store, then you canadd your email address to your existing PayPal account.

When you set up a new PayPal account you need to verify your business information, and complete theKnow Your Customer (KYC) procedure. If you have any questions about creating your account, then contactPayPal Customer Support.

If you want to issue refunds or manually capture payments using PayPal, then you need to give Shopify permissions from your PayPal account.

For security, only the store owner can edit your store's PayPal Express information.


##### Note

If you've used another PayPal account recently, then the email for that account might already be filled in. Make sure you're using the email for the account you want to connect to your store.


##### Steps:

- From your Shopify admin, go toSettings>Payments.
- In thePayPalsection, select your PayPal account type.
- ClickActivate.
- Enter the email address for your PayPal account, then clickNext.
- Enter the password for your PayPal account, then clickLog In.
- On the PayPal permissions page, clickI Give Permission.
- On the PayPal confirmation page, clickGo back to Shopify.
- Make atest transactionto make sure everything is set up properly.

From your Shopify admin, go toSettings>Payments.

In thePayPalsection, select your PayPal account type.

ClickActivate.

Enter the email address for your PayPal account, then clickNext.

Enter the password for your PayPal account, then clickLog In.

On the PayPal permissions page, clickI Give Permission.

On the PayPal confirmation page, clickGo back to Shopify.

Make atest transactionto make sure everything is set up properly.

### PayPal Seller Protection

*Source: https://help.shopify.com/en/manual/payments/paypal/paypal-seller-protection*


## PayPal Seller Protection

If your customers use PayPal as a payment method, then you might be eligible forPayPal Seller Protection. If your customers place their order using PayPal wallet with Shopify Payments inFrance, or PayPal Wallet with Shopify Payments in theUnited States, then you might be eligible for PayPal Seller Protection.

Seller Protection protects you from chargebacks, reversals, and certain claims for the full amount on eligible payments. Protection is available for two types of customers complaints:

- Unauthorized transaction: A transaction that the account holder claims they didn't authorize. This includes both internal claims made through PayPal and external chargebacks made through the card issuer.
- Item Not Received (INR): A claim made through PayPal that the customer paid for an item but didn't receive it. Seller Protection does not cover chargebacks for Item Not Received.

Orders purchased through PayPal will have one of following Seller Protection ratings:

- Eligible: the order is protected by PayPal's Seller Protection for unauthorized payments and items not received.
- Ineligible: the order isn't protected by Seller Protection.


##### Note

PayPal Seller Protection isn't managed by Shopify. If you're having issues with a PayPal transaction, then you shouldcontact PayPal. Shopify can't manage or access your PayPal account.


### Eligibility criteria

To be eligible for Seller Protection you need to meet the requirements for the respective eligibility category.

If youedit an orderafter it's been deemedEligibleforPayPal Seller Protection, then the order is evaluated again. In some cases, the changes that you make can cause an order's eligibility rating to change.


#### Unauthorized transaction category

- The item must be a physical good that can be shipped, or a virtual good that meetsintangible goods additional requirements.
- The item must be shipped to the same address that's listed on the transaction and order pages underShipping address.
- You must respond to Paypal's request for documentation or other information promptly.
- The payment must be rated asEligibleon the transaction page for chargebacks.
- You must provideproof of delivery.


#### Item not received category

- The item must be a physical good that can be shipped, or a virtual good that meetsintangible goods additional requirements.
- The item must be shipped to the same address that's listed on the transaction and order pages underShipping address.
- You must respond to Paypal's request for documentation or other information promptly.
- The payment must be rated asEligibleon the transaction page for chargebacks.
- You must provideproof of delivery. Signature confirmation is required for orders of $750 USD or more.


##### Note

PayPal Seller Protection for the 'Item Not Received' category applies to claims made within PayPal's Resolution Center. It does not extend to 'Item Not Received' chargebacks filed with an external card issuer.


##### Note

PayPal recommends shipping an item within seven days of payment receipt. If the payment is for a pre-ordered item, then you need to ship within the time frame that you specified in the item listing.


#### Items not covered by PayPal Seller Protection

To learn which items and transactions aren't covered, refer to PayPal'slist of items and transactions that aren't covered by Seller Protection.


##### Caution

If you're having issues with a PayPal transaction, then you cancontact PayPal. Shopify can't manage or access your PayPal account. Make sure to reviewPayPal's location-specific User Agreementbefore you contact PayPal. If the order was placed using PayPal Wallet on Shopify Payments in France, or PayPal Wallet for Shopify Payments in the United States, then you can contact Shopify Support.

### Understanding Reference Transactions for automatic billing with PayPal Express Checkout

*Source: https://help.shopify.com/en/manual/payments/paypal/reference-transactions*


## Understanding Reference Transactions for automatic billing with PayPal Express Checkout

In certain scenarios, apps might require automatic customer charges, such as for subscriptions or post-purchase offers. To facilitate this process, a billing agreement is established in PayPal between you and the customer. To activate billing agreements, you must obtain approval from PayPal forReference Transactions, a feature that allows for automatic customer charges.


### Obtaining reference transactions approval

When PayPal Express is active on your store, Shopify automatically requests Reference Transactions approval from PayPal on your behalf. This request is triggered when Shopify detects the use of an app that charges customers automatically. If you haven't yet been approved for Reference Transactions with PayPal and a customer places an order involving a subscription, then Shopify hides PayPal as a payment option during checkout. However, if you're using apost-purchase upsell app, then PayPal still displays as a payment option during checkout, even without Reference Transactions approval. At the same time, any post-purchase offers generated by the upsell app generates don't display to the customer. If you haven’t received approval from PayPal, then you might want to contactPayPal support.


### Checking approval status

Before Shopify can request approval for Reference Transactions from PayPal, you must complete the setup of your PayPal account. After the request is submitted on your behalf, you can verify your approval status for Reference Transactions by checking the status of your request on thePaymentspage of your Shopify admin.

PayPal communicates the approval status for Reference Transactions by email. In some cases, PayPal might reach out for additional information before granting approval. After you're approved, Shopify displays PayPal Express as a payment option on your store for orders involving automatic billing.


### Handling denials and seeking assistance

If your PayPal account is denied approval for Reference Transactions, then PayPal might not notify you directly. To confirm the status of your request, you can check thePaymentspage of your Shopify admin. You can also reach out to your PayPal account manager or visit thePayPal contact pagewhen logged into your PayPal account.

### Set up PayPal Express Checkout on your store

*Source: https://help.shopify.com/en/manual/payments/paypal/set-up-paypal*


## Set up PayPal Express Checkout on your store

When you create your Shopify store, a PayPal Express Checkout account is automatically generated using the email address that you use to sign in. This account allows you to receive payments from PayPal orders. If you already have a PayPal account associated with the email that you use for your store, then you can start receiving payments immediately. However, for full functionality, including issuing refunds and capturing payments manually, you need to complete the setup of your PayPal account. If you choose not to use PayPal, then you can deactivate it in your Shopify admin.

If you don't have a PayPal professional business account linked to the email that you use for your store, then you can eitheradd your email to an existing PayPal accountorsign up for a new PayPal business accountusing the same email address you use to sign into your store.

For security, only the store owner can edit your store's PayPal Express information.


##### Grow your business

If you need help setting up PayPal Express Checkout, then you can hire a Shopify Partner.
Learn more abouthiring a Shopify Partner.


### Finish setting up your PayPal account

If you've used another PayPal account recently, then the email for that account might already be filled in. Make sure you're using the email for the account that you want to connect to your store. To find your PayPal account email address, go toSettings>General, and then find yourStore emailin theStore detailssection.

If you receive an error indicatingpayment is pending, then it suggests that the payment was sent to an unverified PayPal account at the time of order creation. You need to verify your account email address, after which it could take up to two business days for the payment to be deposited. Before you mark the order as paid, you should confirm that you've received payment. Refer to the instructions provided on thePayPal help centerfor more information on how to confirm your email address.


```
payment is pending
```


##### Caution

PayPal Standard isn't an available payment method integration.


##### Steps:

- From your Shopify admin, go toSettings>Payments.
- In theAdditional payment methodssection, clickSetup incompletenext toPayPal.
- ClickComplete setup.
- Enter the email address for your PayPal account, and then clickNext.
- Enter the password for your PayPal account, and then clickNext.
- On theTell us about your businesspage, enter your business details.
- Review and select the policy and permissions statements, and then clickAgree and Create Account.
- On theDescribe your businesspage, do the following:
- Select your business type from the drop-down menu.
- Enter your business details.
- ClickNext.
- On theTell us more about youpage, enter your details, and then clickSubmit.
- On the confirmation page, clickGo back to Shopify.
- Make a test transaction to confirm that everything is set up properly.

From your Shopify admin, go toSettings>Payments.

In theAdditional payment methodssection, clickSetup incompletenext toPayPal.

ClickComplete setup.

Enter the email address for your PayPal account, and then clickNext.

Enter the password for your PayPal account, and then clickNext.

On theTell us about your businesspage, enter your business details.

Review and select the policy and permissions statements, and then clickAgree and Create Account.

On theDescribe your businesspage, do the following:

Select your business type from the drop-down menu.

Enter your business details.

ClickNext.

On theTell us more about youpage, enter your details, and then clickSubmit.

On the confirmation page, clickGo back to Shopify.

Make a test transaction to confirm that everything is set up properly.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- In theAdditional payment methodssection, tapSetup incompletenext toPayPal.
- TapComplete setup.
- Enter the email address for your PayPal account, and then tapNext.
- Enter the password for your PayPal account, and then tapNext.
- On theTell us about your businesspage, enter your business details.
- Review and select the policy and permissions statements, and then tapAgree and Create Account.
- On theDescribe your businesspage, do the following:
- Select your business type from the drop-down menu.
- Enter your business details.
- TapNext.
- On theTell us more about youpage, enter your details, and then tapSubmit.
- On the confirmation page, tapGo back to Shopify.
- Make a test transaction to confirm that everything is set up properly.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

In theAdditional payment methodssection, tapSetup incompletenext toPayPal.

TapComplete setup.

Enter the email address for your PayPal account, and then tapNext.

Enter the password for your PayPal account, and then tapNext.

On theTell us about your businesspage, enter your business details.

Review and select the policy and permissions statements, and then tapAgree and Create Account.

On theDescribe your businesspage, do the following:

Select your business type from the drop-down menu.

Enter your business details.

TapNext.

On theTell us more about youpage, enter your details, and then tapSubmit.

On the confirmation page, tapGo back to Shopify.

Make a test transaction to confirm that everything is set up properly.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- In theAdditional payment methodssection, tapSetup incompletenext toPayPal.
- TapComplete setup.
- Enter the email address for your PayPal account, and then tapNext.
- Enter the password for your PayPal account, and then tapNext.
- On theTell us about your businesspage, enter your business details.
- Review and select the policy and permissions statements, and then tapAgree and Create Account.
- On theDescribe your businesspage, do the following:
- Select your business type from the drop-down menu.
- Enter your business details.
- TapNext.
- On theTell us more about youpage, enter your details, and then tapSubmit.
- On the confirmation page, tapGo back to Shopify.
- Make a test transaction to confirm that everything is set up properly.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

In theAdditional payment methodssection, tapSetup incompletenext toPayPal.

TapComplete setup.

Enter the email address for your PayPal account, and then tapNext.

Enter the password for your PayPal account, and then tapNext.

On theTell us about your businesspage, enter your business details.

Review and select the policy and permissions statements, and then tapAgree and Create Account.

On theDescribe your businesspage, do the following:

Select your business type from the drop-down menu.

Enter your business details.

TapNext.

On theTell us more about youpage, enter your details, and then tapSubmit.

On the confirmation page, tapGo back to Shopify.

Make a test transaction to confirm that everything is set up properly.


### Checkout language configuration

Shopify shares with PayPal Express Checkout which language to use during checkout based on your store'scheckout languagesettings. If your checkout language is set to English, then Shopify attempts to detect the customer's location to inform PayPal about the preferred language for display.

Shopify considers the customer's shipping address and their location based on the IP address to set the language preference. In cases where customer details are unavailable before checkout, PayPal uses your store address from theSettings>Generalpage underStore detailsto determine the language displayed during checkout.


### Address handling in PayPal Express Checkout

PayPal Express Checkout automatically fills the billing address fields with the customer's shipping address during checkout. Customers can edit this information by clickingChange....

Shopify sends only one address to PayPal, typically the shipping address. This setup is unchangeable because there's no way for Shopify to know ahead of time whether the customer has a PayPal account. As a result, Shopify can't send the billing address, such as when the customer is paying with a credit card instead.

When using PayPal Express Checkout as an accelerated checkout payment solution, your customers billing address might be missing when they select pickup in store.


##### Tip

Shopify Plus stores can work with a developer or Shopify Partner to make advanced customizations to their checkout.


### Testing PayPal Express Checkout integration

If your store is on atrial plan, then you need select a paid plan to activate your checkout and make a test transaction. The trial end date remains unchanged.

To test credit card processing, create a test product and make a purchase from your store using a different PayPal account than the one designated to receive payments on your store.


### Deactivate PayPal Express Checkout

If you don't want to use PayPal Express Checkout, then you can deactivate it in your Shopify admin. Your account details will be saved and you can reactivate PayPal Express Checkout at any time.


##### Steps:

- From your Shopify admin, go toSettings>Payments.
- In theAdditional payment methodssection, clickPayPal.
- ClickDeactivate.

From your Shopify admin, go toSettings>Payments.

In theAdditional payment methodssection, clickPayPal.

ClickDeactivate.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- In theAdditional payment methodssection, tapPayPal.
- TapDeactivate.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

In theAdditional payment methodssection, tapPayPal.

TapDeactivate.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- In theAdditional payment methodssection, tapPayPal.
- TapDeactivate.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

In theAdditional payment methodssection, tapPayPal.

TapDeactivate.

## Shop Cash

*Source: https://help.shopify.com/en/manual/payments/shop-cash*


## Shop Cash

Shop Cash is a rewards program available to Shop app customers with billing addresses and verified phone numbers in the United States and Canada. Shop Cash can be earned and redeemed only through stores in the United States and Canada, when a purchase is made in theShop appor on theShop website.

You can't opt out of accepting Shop Cash as a payment method.

Your customers can learn more about Shop Cash by visiting theShop Help Center.


##### Note

As of March 31, 2025, somecustomer notificationtemplates have been updated to displayShop Campaignsoffers andShop Cashin the transaction record. Learnwhich notification templates are impacted, and how to edit your customer notification templates to display Shop Campaigns offers and Shop Cash in the transaction record.


### Get paid with Shop Cash

When a customer uses Shop Cash towards an order, their Shop Cash is applied first, and any remaining balance is paid for with Shop Pay.

You get paid for orders made using Shop Cash as a payment method the same way that you're paid forShop Payorders. When youview a payoutthat includes Shop Cash, the payment type displays on the statement asShop Cash Credit. Shopify funds Shop Cash, and there's no additional cost to you to accept Shop Cash beyond theShopify Payments payout feesthat are deducted from your payout.

Payouts for purchases made with Shop Cash are processed four times daily at 12:00 am, 6:00 am, 12:00 pm, and 6:00 pm ET. Depending on how many Shop Cash orders were placed since the last processing time, eachShop Cash Creditpayout transaction may cover one or multiple orders. You canview your payout transactionsto access a full breakdown of orders associated with Shop Cash.

Shop Cash also appears as a payment method in your Shopify analytics, as part of yourfinance reports.


##### Note

Some third-party integrations, such as enterprise resource planning systems (ERPs), order management systems, fulfillment systems, or apps, might not recognize Shop Cash as a payment method. If your store uses an integration that doesn't recognize Shop Cash, then you can mapshop_cashas a new payment method. Contact the provider of your third-party app or system for help.


```
shop_cash
```


### Refund an order paid for with Shop Cash

When you fully refund an order that was made using Shop Cash, the refund is first applied to the card that your customer used with Shop Pay. Any remaining balance is then credited back to the customer in Shop Cash. Customers can check their Shop Cash balance in the Shop app.

For example, if a customer pays for a $100 order with $20 Shop cash, and $80 through Shop Pay, then they're refunded up to $80 to their Shop Pay payment method. The rest of the refund is credited back to their Shop Cash balance.

If you partially refund an order that includes Shop Cash as a payment type, then you can choose the refund amount that's refunded to the Shop Pay payment method, and how much is credited back to the customer's Shop Cash balance.

Learn how torefund an order made with Shop Pay.

## Shop Pay accelerated checkout for fast, secure payments

*Source: https://help.shopify.com/en/manual/payments/shop-pay*


*This section contains 12 subsection(s)*

### Customer accounts

*Source: https://help.shopify.com/en/manual/customers/customer-accounts/new-customer-accounts*


*This section contains 11 subsection(s)*

### Shop

*Source: https://help.shopify.com/en/manual/online-sales-channels/shop*


*This section contains 15 subsection(s)*

### Requirements for displaying your store in Shop

*Source: https://help.shopify.com/en/manual/online-sales-channels/shop/eligibility/requirements*


## Requirements for displaying your store in Shop


##### Note

The list of merchant requirements is subject to change without notice.

To have your store displayed in Shop, there are certain requirements that your store must meet. These requirements ensure a consistent experience for merchants and customers. It's important to review and fulfill the following main criteria:

- Compliance with Terms of Service and Acceptable Use Policy- Your store complies with Shopify'sTerms of ServiceandAcceptable Use Policy.
- Active Starter plan or higher- Your store is on an active Starter plan or higher. Learn more aboutchecking or upgrading your current plan.
- Activation of Shopify Payments- Your store hasShopify Paymentsactivated. Learn more aboutShopify Payments requirements.
- Activation of Shop Pay- Your store hasShop Pay activated.
- Chargeback rate- Your store has had a chargeback rate of less than 1% in the last six months. Your chargeback rate includes any chargebacks placed on transactions that are processed with Shopify Payments.
- Shop visibility- Eligible merchants are automatically added to become searchable within the Shop app. You don't need to have theShop channelinstalled to be eligible, though installing it gives you access to additional features and settings. Orders can still come through the Shop app even if the sales channel isn't installed.
- Product eligibility- At least one of your products meets Shop's product eligibility requirements. If you sell a combination of prohibited products and approved products, then only approved products display in Shop. Learn more aboutproduct eligibility troubleshooting.
- Online Store sales channel- Your store has theOnline Storesales channel, and the store isn't password protected. Learn more aboutremoving your store password.
- App compatibility- You're not using any password control or age verification apps such as Advanced Registration, B2B Login Access Management, Login to View Price, and MagicPass Wholesale.TheLocksmithpassword control app is an exception, and is compatible with Shop. If you lock certain products with Locksmith, then your store still displays on Shop, and your locked products remain hidden on your Shop Store.

If you make changes to your store to meet the eligibility requirements to sell on Shop, then it can take up to 48 hours for the changes to come into effect and for the approval status to update.

### Shop sign-in features

*Source: https://help.shopify.com/en/manual/online-sales-channels/shop/sign-in-features*


## Shop sign-in features

Shop Pay and Shop sign-in features are offered by Shopify as a direct service to customers to streamline their shopping experience on Shopify stores. After you activateShop Payon your online store, Shopify collects associated data directly from Shop account users who choose to use these features. This includes data collected as they browse your storefront after signing-in with Shop, consistent with Shopify'sPrivacy Policy.

Sign in with Shop on customer accountsis available on stores that usecustomer accountsorlegacy customer accounts.

Sign in with Shop activation depends on whether you use Shop Pay and your customer account type:

- Sign in with Shop is activated automatically on stores usingcustomer accounts with Shop Pay activated.
- Stores usingcustomer accounts without Shop Pay activatedcan turn Sign in with Shop on or off. The following default settings apply depending on your store's plan:Sign in with Shop is turned on by default for stores on the Shopify, Shopify Advanced, and Retail plans.Sign in with Shop is turned off by default for stores on the Shopify Plus plan.
- Stores usinglegacy customer accounts, can activate Sign in with Shop only when Shop Pay is also activated.

Customers signed in with Shop can check out in one tap with their saved shipping and billing information automatically pre-filled with Shop Pay, and activate syncing features across their Shopify experience. Customers are also signed in to the online store automatically after they've completed checkout on your store using Shop Pay. Learn more about theShop customer experience.

You can also add the followingShop sign-in featuresto your store to offer your customers a more personalized shopping experience:

- Add aSign in with Shopbuttonto any page on your store to prompt your customers to sign into your storefront using their Shop credentials.
- Add aFollow on Shopbuttonto let customers follow your store in the Shop app. Followers receive store updates through push notifications, in-app messages, and feed recommendations.
- Lead capture with Shopintegrates with your existing lead capture forms to remove the friction of searching, copying, and pasting discount codes for your customer. After Shop customers sign in, their discount code automatically applies at checkout.


##### Grow your business

Want to learn more about how Shop sign-in features can benefit your store? Refer toHow to Boost Conversions With Shop's Sign-in Features.

### Activating Shop Pay

*Source: https://help.shopify.com/en/manual/payments/shop-pay/activating-shop-pay*


## Activating Shop Pay

To activate Shop Pay on your Shopify store, follow the steps based on your device. After you've completed these steps, your customers can use Shop Pay to check out on your store. If you want to customize the language of your Shop Pay checkout, then you can refer to the article onupdating Shop Pay checkout default wording.

Activating Shop Pay also adds the followingShopfeatures to your store when eligible:

- Sell with Shopis automatically activated on stores using Shop Pay that meet allShop channel eligibility requirements. This feature displays your eligible products in theShop appfor customers to discover and purchase.
- Sign in with Shopis automatically activated on stores using Shop Pay andcustomer accounts. This feature lets customers sign in to your online store using their Shop account for a more personalized shopping experience and one-tap checkout.


##### Note

You can't simulate a test order through Shop Pay. To test Shop Pay, you must place a real order and then cancel and refund it. Refer toplacing a test order with a real transactionfor more information.


### Receive payouts for payments made through Shop Pay

It's important to complete the setup for Shop Pay, including your business details and banking information, to receive payouts. If you don't complete the setup within 21 days of receiving your first payment through Shop Pay, then all payments will be automatically refunded to the customer. Learn more aboutgetting paid with Shop Pay.


### Activate Shop Pay

- From your Shopify admin, go toSettings>Payments.
- In theShopify Paymentssection, clickManage.
- In theShop Paysection, checkShop Pay.
- ClickSave.

From your Shopify admin, go toSettings>Payments.

In theShopify Paymentssection, clickManage.

In theShop Paysection, checkShop Pay.

ClickSave.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- In theShopify Paymentssection, clickManage.
- In theShop Paysection, checkShop Pay.
- ClickSave.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

In theShopify Paymentssection, clickManage.

In theShop Paysection, checkShop Pay.

ClickSave.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- In theShopify Paymentssection, clickManage.
- In theShop Paysection, checkShop Pay.
- ClickSave.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

In theShopify Paymentssection, clickManage.

In theShop Paysection, checkShop Pay.

ClickSave.


### Shop Pay for third-party gateways

Shop Pay can also be activated as anaccelerated checkoutfor third-party gateways, allowing customers to use Shop Pay on your online store.Facebook, and Instagram.


#### Shop Pay for third-party gateways eligibility requirements

To activate Shop Pay for third-party gateways, your store needs to meet the following requirements:

- Your online store is located in Australia, France, or the United States.
- Your online store meets theShopify Paymentsrequirements for your location:Requirements for Shopify Payments in AustraliaRequirements for Shopify Payments in FranceRequirements for Shopify Payments in the United States
- To use the Global-e third-party payment gateway with Shop Pay, you need to contactGlobal-e, and thenactivate Shop Pay for Global-e payment gateway in your Shopify admin.


#### Activate Shop Pay for third-party gateways

- From your Shopify admin, go toSettings>Payments.
- In theThird-party payment providerssection, clickManage.
- In theShop Paysection, checkEnable Shop Pay.
- ClickSave.
- In theShop Paysection, clickComplete set up.
- Enter the required details about your online store and banking information, and then clickSave.

From your Shopify admin, go toSettings>Payments.

In theThird-party payment providerssection, clickManage.

In theShop Paysection, checkEnable Shop Pay.

ClickSave.

In theShop Paysection, clickComplete set up.

Enter the required details about your online store and banking information, and then clickSave.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- In theThird-party payment providerssection, clickManage.
- In theShop Paysection, checkEnable Shop Pay.
- ClickSave.
- In theShop Paysection, clickComplete set up.
- Enter the required details about your online store and banking information, and then clickSave.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

In theThird-party payment providerssection, clickManage.

In theShop Paysection, checkEnable Shop Pay.

ClickSave.

In theShop Paysection, clickComplete set up.

Enter the required details about your online store and banking information, and then clickSave.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- In theThird-party payment providerssection, clickManage.
- In theShop Paysection, checkEnable Shop Pay.
- ClickSave.
- In theShop Paysection, clickComplete set up.
- Enter the required details about your online store and banking information, and then clickSave.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

In theThird-party payment providerssection, clickManage.

In theShop Paysection, checkEnable Shop Pay.

ClickSave.

In theShop Paysection, clickComplete set up.

Enter the required details about your online store and banking information, and then clickSave.

### Guidelines for using the Shop Pay logo

*Source: https://help.shopify.com/en/manual/payments/shop-pay/assets*


## Guidelines for using the Shop Pay logo

When you use Shop Pay logos, then you agree to Shop Pay Trademark Usage Guidelines, and understand that violating these guidelines will result in the termination of your license, or permission to use Shop Pay brand assets. Make sure that you follow the Shopify guidelines for using the Shop Pay logos correctly.

You can download all Shop Pay logos as a zip file that includes .eps, .jpg, .png, and .svg. Whenever possible, display the Shop Pay logo in full color.

Download all Shop Pay logos

For guidance on using Shop Pay Installments brand artwork, refer tousing Shop Pay Installments artwork.

For guidance on using the Shopify brand, including The Shopping Bag and the italicized Shopify wordmark, refer tousing our brand.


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

Download Shop Pay monotone logos


### Clear space around the Shop Pay logo

When you use Shop Pay logos, always keep a clear space or padding of 'X' around the logo to maximize its visual impact in every composition.

'X' refers to the height of the logo.


### Minimum size of the Shop Pay logo

To maintain the visual integrity of the Shop Pay logo, don't scale it below 105 x 25 pixels (px).


### Best practices

When you use the Shop Pay logo in your online store, consider the recommendations in the following table.

Here are some examples of what you should avoid when using the Shop Pay logo.

Learn more aboutdesigning for web accessibility.


### Add payment buttons

If you're using Shop Pay, then you can use theShop Paycheckout button or theBuy with Shop Paybutton.


##### Note

Shop Pay buttons can't be edited.


#### Shop Pay checkout button

TheShop Paycheckout button is located in dedicated express checkout sections. The button is often used when it's bundled with other express payment options on cart pages or on checkout.


#### Buy with Shop Pay button

TheBuy with Shop Paybutton is used when it’s isolated and lacks further context on the page. The inclusion of the wordsBuy withlets your customers know what happens when they click the button. This button is often used on product pages where it creates a cart and sends the customer directly to Shop Pay.

Download all Shop Pay payment buttons


### Trademark usage guidelines

These guidelines explain how you must use and visually present the Shop Pay brand assets. Use of the Shop Pay brand assets indicates your acceptance of these guidelines and that you understand that your use of these brand assets in violation of these guidelines will result in automatic termination of your license and/or permission to use them.

- You may only use these brand assets following the guidelines set out on this page and only for the purpose of promoting the store of a Shopify merchant that has activated Shop Pay, unless otherwise expressly authorized in writing.
- Your use of these brand assets must not mislead consumers as to our sponsorship of, affiliation with or endorsement of your company or your products or services.
- The brand assets, including “Shop Pay” and the Shop Pay logo, are our exclusive property, and all goodwill that results from your use of any of those brand assets will be solely to our benefit and you will not take any action that is at odds with our ownership of those brand assets. Where used on a web page these brand assets should include embedded hyperlinks to our homepage:www.shopify.com.
- Our brand assets must be used in a respectful manner. They may not be used in a way that harms us, our products or services, or in a manner which, in our opinion, lessens or otherwise damages our reputation or the goodwill in our trademarks or any other brand assets we own. In other words, don't associate our brand assets with any illicit or illegal activities or use them in a way that is deceptive or harmful.

### Deactivating Shop Pay

*Source: https://help.shopify.com/en/manual/payments/shop-pay/deactivating-shop-pay*


## Deactivating Shop Pay

To deactivate Shop Pay on your Shopify store, follow the steps based on your device. After you deactivate Shop Pay, your customers won't have the option to use Shop Pay as a checkout method. To reactivate Shop Pay in the future, you can follow thesteps to activate Shop Pay.


### Considerations for deactivating Shop Pay

Remember, Shop Pay provides a seamless and convenient checkout experience for your customers. Before deactivating Shop Pay, consider the impact of deactivating it on your store's conversion rates and customer satisfaction.


#### Impact on subscriptions

Subscriptions that were created when Shop Pay was active are designed to use Shop Pay for the entire duration of the subscription. If you deactivate Shop Pay, then subscription payments will fail because Shop Pay is no longer activated. After multiple failed billing attempts, the subscriptions are cancelled. This applies to all subscription apps that use Shop Pay as a payment method.

- When you deactivate Shop Pay, then subscription payments will fail because Shop Pay is no longer activated.
- After multiple failed billing attempts, the subscriptions will be cancelled.
- This applies to all subscription apps that use Shop Pay as a payment method.

Before deactivating Shop Pay it's crucial to handle existing subscriptions to avoid disruption to your subscribers.

- Review all active subscriptions in yoursubscription management dashboard.
- Contact your subscribers to inform them about the upcoming change.
- Work with your subscription app provider to manage the transition.


### Deactivate Shop Pay

- From your Shopify admin, go toSettings>Payments.
- In theShopify Paymentssection, clickManage.
- ClickManage payment methods.
- In theShopsection, deactivate theShop Payoption.
- On theDeactivate Shop Paydialog, clickDeactivate.

From your Shopify admin, go toSettings>Payments.

In theShopify Paymentssection, clickManage.

ClickManage payment methods.

In theShopsection, deactivate theShop Payoption.

On theDeactivate Shop Paydialog, clickDeactivate.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- In theShopify Paymentssection, clickManage.
- Tap⋮, and then selectManage payment methods.
- In theShopsection, deactivate theShop Payoption.
- On theDeactivate Shop Paydialog, clickDeactivate.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

In theShopify Paymentssection, clickManage.

Tap⋮, and then selectManage payment methods.

In theShopsection, deactivate theShop Payoption.

On theDeactivate Shop Paydialog, clickDeactivate.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- In theShopify Paymentssection, clickManage.
- Tap⋮, and then selectManage payment methods.
- In theShopsection, deactivate theShop Payoption.
- On theDeactivate Shop Paydialog, clickDeactivate.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

In theShopify Paymentssection, clickManage.

Tap⋮, and then selectManage payment methods.

In theShopsection, deactivate theShop Payoption.

On theDeactivate Shop Paydialog, clickDeactivate.

### Shopify Protect for Shop Pay

*Source: https://help.shopify.com/en/manual/payments/shop-pay/shopify-protect*


*This section contains 4 subsection(s)*

### Delivery methods

*Source: https://help.shopify.com/en/manual/shipping/setting-up-and-managing-your-shipping/local-methods*


*This section contains 3 subsection(s)*

## Shop Pay Installments

*Source: https://help.shopify.com/en/manual/payments/shop-pay-installments*


*This section contains 9 subsection(s)*

### Activating Shop Pay Installments

*Source: https://help.shopify.com/en/manual/payments/shop-pay-installments/activating-shop-pay-installments*


## Activating Shop Pay Installments


##### Note

Shop Pay Installments is available to eligible stores in the United States, Canada, and the United Kingdom.

Shop Pay Installments is available only to the following stores that meetShop Pay Installment's eligibility requirementsand have both Shopify Payments and Shop Pay activated:

- Stores in the United States that sell in USD
- Stores in Canada that sell in CAD
- Stores in the United Kingdom that sell in GBP

If you'reeligibleto use Shop Pay Installments, then you can activate it.

Your customers must also meet certaineligibility requirements.


##### Note

Premium installments options, including 0% monthly financing and longer terms, are now available to eligible merchants. To check if your store is eligible, follow the steps to activate Shop Pay Installments.


### Activate Shop Pay Installments

- From your Shopify admin, go toSettings>Payments.
- In theShopify Paymentssection, clickManage.
- In theShop Paysection, checkShop Pay Installments, and then clickSave.
- Optional: To check your eligibility forPremium installments options, clickManageunderShop Pay Installments.If you're eligible for the premium package, then clickSelect premium packageto accept the premium financing options that you're offered.

From your Shopify admin, go toSettings>Payments.

In theShopify Paymentssection, clickManage.

In theShop Paysection, checkShop Pay Installments, and then clickSave.

Optional: To check your eligibility forPremium installments options, clickManageunderShop Pay Installments.


### Shop Pay Installments for Shopify POS

If you useShopify POSto sell your products in person, then you can offer Shop Pay Installments to customers in store. Learn how toactivate Shop Pay Installments for Shopify POS.


##### Note

Shop Pay Installments for retail locations is available only to stores in the United States. If your store isn't located in the United States, then you can’t activate Shop Pay Installments for retail locations, and you shouldn’t promote Shop Pay Installments for in-store purchases.


### Order export CSV structure for Shop Pay Installments

When you export a comma-separated values (CSV) spreadsheet of your orders from theOrderspage of your Shopify admin, thePayment Methodfield displaysShopify Paymentsinstead ofShop Pay Installmentsto describe how the order was paid for. Learn more aboutexporting orders to a CSV file.

### Shop Pay Installments cart page banner

*Source: https://help.shopify.com/en/manual/payments/shop-pay-installments/cart-banner*


## Shop Pay Installments cart page banner

The Shop Pay Installments cart banner is displayed below the subtotal on the cart page. This banner lets customers know that they have the option to pay for orders in installments.

After you've activated Shop Pay Installments, you'll need to add the cart page banner.


### Add the cart page banner

If you're comfortable reading and editing theme code, then you canidentify where to make changesandupdate the cart form.


#### Identify where to make changes

The code for the cart banner needs to be included inside every page where the cart is displayed, preferably close to the subtotal. Depending on your theme, the cart subtotal can be found in various locations. However, the following are common locations where you might find the cart subtotal:

- cart-template.liquid
- main-cart-footer.liquid
- cart.liquid


```
cart-template.liquid
```


```
main-cart-footer.liquid
```


```
cart.liquid
```


##### Tip

If you're not comfortable reading and editing theme code, then you can have your theme updated for free bysubmitting a request to HeyCarson. HeyCarson is a Shopify Partner agency that's partnered with Shopify to help you update your theme with the Shop Pay Installments cart page andproduct pagebanners.


#### Update the cart form


##### Tip

Before making any changes,duplicate your themeand make changes in the duplicate so that you can more easily revert any changes that you make.


##### Steps:

- From your Shopify admin, go toOnline Store>Themes.
- Find the theme you want to edit, click the…button to open the actions menu, and then clickEdit code.
- Open the relevant file.
- Find the line that contains the cart subtotal.
- Create a new line directly below and paste the following on that line:

From your Shopify admin, go toOnline Store>Themes.

Find the theme you want to edit, click the…button to open the actions menu, and then clickEdit code.

Open the relevant file.

Find the line that contains the cart subtotal.

Create a new line directly below and paste the following on that line:


```
{% form 'cart', cart %}
{{ form | payment_terms }}
{% endform %}
```

- ClickSave.

- From theShopify app, tap.
- In theSales channelssection, tapOnline Store.
- TapManage themes.
- Find the theme you want to edit, click the…button to open the actions menu, and then clickEdit code.
- Open the relevant file.
- Find the line that contains the cart subtotal.
- Create a new line directly below and paste the following on that line:


```
{% form 'cart', cart %}
{{ form | payment_terms }}
{% endform %}
```

- ClickSave.

- From theShopify app, tap.
- In theSales channelssection, tapOnline Store.
- TapManage themes.
- Find the theme you want to edit, click the…button to open the actions menu, and then clickEdit code.
- Open the relevant file.
- Find the line that contains the cart subtotal.
- Create a new line directly below and paste the following on that line:


```
{% form 'cart', cart %}
{{ form | payment_terms }}
{% endform %}
```

- ClickSave.

### Shop Pay Installments customer experience

*Source: https://help.shopify.com/en/manual/payments/shop-pay-installments/customer-experience*


## Shop Pay Installments customer experience


##### Note

Shop Pay Installments is available to eligible stores in the United States, Canada, and the United Kingdom.

Use this page to learn about your customers' online checkout experience with Shop Pay Installments, how to refund an order that was made using Shop Pay Installments, and the Shop Pay Installments Purchasing Power early access feature.


### Eligibility requirements for customers

To pay for an order using Shop Pay Installments, customers must meet certain eligibility requirements. For example, the customer must have a billing address in the United States, Canada, or the United Kingdom, and be signed up forShop Pay. The total order amount that the customer is paying for must be between the following amounts depending on their location:

- $35 to $30,000 USD in the United States
- $35 to $30,000 CAD in Canada
- £50 to £30,000 GBP in the United Kingdom

To learn more details about customer eligibility for Shop Pay Installments, refer toShop Pay Installments eligibility and requirementson the Shop Help Center.


### Available installments payment options

Your customers can choose between the following installment payment options at checkout, depending on their location and their order amount.


#### Installments payment options in the United States

Customers in the United States can choose from the following payment options at checkout, depending on their order amount:

- Two biweekly, interest-free payments, for orders from $35 to $50 USD.
- Four biweekly, interest-free payments, for orders from $50 to $999.99 USD.
- Monthly payments for orders from $150 to $30,000 USD. Monthly installment orders are interest-bearing from 0 to 36% APR where available and subject to federal, state, and provincial regulatory limitations. Orders paid for in monthly installments can be paid in 3, 6, 12, 18, or 24 months depending on the purchase amount.If an order exceeds $20,000 USD, then the customer pays a down payment for the remaining balance upfront. For example, if the order total is $25,000 USD, then the customer pays $5,000 USD upfront, and the remaining $20,000 USD is split into equal, interest-bearing, monthly payments.


#### Installments payment options in Canada

Customers in Canada can choose from the following payment options at checkout, depending on their order amount:

- Two biweekly, interest-free payments, for orders from $35 to $50 CAD.
- Four biweekly, interest-free payments, for orders from $50 to $999.99 CAD.
- Monthly payments for orders from $150 to $30,000 CAD. Monthly installment orders are interest-bearing from 0 to 31.99% APR where available and subject to provincial regulatory limitations. Orders paid for in monthly installments can be paid in 3, 6, 12, 18, or 24 months depending on the purchase amount. A down payment may be required.If an order exceeds $20,000 CAD, then the customer pays a down payment for the remaining balance upfront. For example, if the order total is $25,000 CAD, then the customer pays $5,000 CAD upfront, and the remaining $20,000 CAD is split into equal, interest-bearing, monthly payments.


#### Installments payment options in the United Kingdom

Customers in the United Kingdom can choose from the following payment options at checkout, depending on their order amount:

- Three interest-free payments for orders from £50 to £999.99 with the initial payment due at checkout.
- Monthly interest-bearing payments for order from £150 to £30,000.  APR ranges up to 35.99% APR with a 22% Representative APR. Orders paid for in monthly installments can be paid in 3, 6, 12, 18 and 24 months depending on the purchase amount.  A down payment may be required.If an order exceeds £17,500, the customer pays a down payment for the remaining balance upfront.  For example, if the order total is £20,000, then the customer pays £2,500 upfront, and the remaining £17,500 is split into equal, interest-bearing, monthly payments.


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

When you refund an order that was made using Shop Pay Installments, you send the payment back to the customer. If a customer requests a refund for an order they've made monthly payments for, then their paid interest isn't refunded to them. Interest is the cost of borrowing, and isn't refundable.

If you issue a refund in the form of store credit or a gift card, then it's important to note that this has no impact on the customer's payment schedule or balance with Affirm. The customer is still required to make all remaining payments to Affirm according to their original payment schedule. For this reason, it's recommended to process refunds back to the customer's original payment method rather than as store credit or gift cards.

The Shop Pay Installments transaction fee isn't returned to you when you issue a refund. Learn more aboutcreating returns and refunds.

### Shop Pay Installments eligibility requirements

*Source: https://help.shopify.com/en/manual/payments/shop-pay-installments/eligibility*


## Shop Pay Installments eligibility requirements


##### Note

Shop Pay Installments is available to eligible stores in the United States, Canada, and the United Kingdom.


### Eligibility requirements

Your store needs to meet the following requirements to activate Shop Pay Installments:

- You have bothShopify PaymentsandShop Payactivated.
- You have only one Shopify Payments account in one market.
- To offer Shop Pay Installments as a payment option to customers in Canada, your store must meet the following requirements:Yourprimary business entityis located in Canada.You have a Canadian Shopify Payments account, with selling and payout currencies set to CAD.
- To offer Shop Pay Installments as a payment option to customers in the United States, your store must meet the following requirements:Yourprimary business entityis located in the United States or Puerto Rico.You have a United States Shopify Payments account, with selling and payout currencies set to USD.
- To offer Shop Pay Installments as a payment option to customers in the United Kingdom, your store must meet the following requirements:Yourprimary business entityis located in the United Kingdom.You have a United Kingdom Shopify Payments account, with selling and payout currencies set to GBP.

Your customers must also meet certaineligibility requirements.


##### Note

Stores with primary business entities in Puerto Rico are eligible to offer Shop Pay Installments as a payment method to customers in the United states. However, Shop Pay Installments isn't available to customers in Puerto Rico.


### Shop Pay Installments account suspensions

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

### Shop Pay Installments FAQ

*Source: https://help.shopify.com/en/manual/payments/shop-pay-installments/faq*


## Shop Pay Installments FAQ


##### Note

Shop Pay Installments is available to eligible stores in the United States, Canada, and the United Kingdom.

Use this page to find answers to frequently asked questions made by online store owners.


### Are there any additional costs to customers?

Depending on the installments option that the customer chooses for their order, interest rates from 0-36% APR might apply (where available and subject to country, state, or provincial regulatory limitations). Aside from interest rates, there are no additional charges or late fees.


### Can I offer Shop Pay Installments in my retail store?

Yes. If you're selling at a retail location with Shopify POS in the United States, then you can offer Shop Pay Installments for checkouts in person. Rates and eligible purchase amounts for in-store installments are the same as online. Learn how toset up Shop Pay Installments for POS.


### Does using Shop Pay Installments impact my customer's credit score?

Creating a Shop Pay Installments account doesn’t impact a customer's credit score.  If a customer chooses to pay for their order using Shop Pay Installments, then the following things might impact their credit score or rating:

- Making a purchase.
- Their payment history with Affirm.
- How much credit has been used, and how long they’ve had credit.


### Are Shop Pay Installments transaction fees returned to me when I issue a refund?

No. When you refund an order that was made using Shop Pay Installments, you send the payment back to the customer. The Shop Pay Installments transaction fee isn't returned to you when you issue a refund. Learn more aboutcreating returns and refunds.


### What if a customer opens a dispute for an order paid with Shop Pay Installments?

If your customer's payment is successfully captured, then they can open a dispute with Affirm. If a customer files a dispute, then Affirm emails your Shopify store owner. You don't receive a notification in your Shopify admin.

If you receive a dispute email from Affirm, then you have 15 days to reply directly to the email with any evidence that you want to provide. After that time, Affirm will resolve the dispute within another 15 days. Affirm holds the disputed funds during the 30 day period, until they've resolved the dispute.

If the dispute resolution is in your favor, then the funds are released back to the bank account that you use for Shopify Payments.

If Affirm resolves the dispute in favor of your customer, then the disputed funds are returned to the customer. There's no additional cost to you if the customer is refunded.


### Can I adjust the price range available for Shop Pay Installments orders?

No. Shop Pay Installments is available only for orders from $35 to $30,000 USD or CAD in the United States or Canada, and orders from £50 to £30,000 GBP in the United Kingdom, including discounts, shipping, and taxes.  Some orders might require a down payment at checkout.

Learn more aboutavailable installment payment options for Shop Pay Installments customers.


### Can I choose which products Shop Pay Installments are available for?

No. Shop Pay Installments can't be customized for each product because Shop Pay Installments is available for all products in your store within the eligible price range, excluding gift cards and subscription products.


### Can customers purchase gift cards using Shop Pay Installments?

No. Customers can't buy gift cards using Shop Pay Installments.


### Can customers purchase subscription products using Shop Pay Installments?

No. Customers can't buy subscription products using Shop Pay Installments.


### How can I help customers that have a question or problem using Shop Pay Installments?

- If a customer has questions about their loan, making a payment, or managing their account, then you can give them the link to Affirm’s Shop Pay Installments Help Center for customers inCanada, theUnited States, or theUnited Kingdom.
- If a customer has questions about Shop Pay or the Shop app, then you can give them the link toPaying in installments with Shop Pay.


### How do I get paid?

After you'vecaptured the paymentfor an order placed using Shop Pay Installments, you'll receive full payment for your order within 1 to 3 business days, excluding the fee incurred for using Shop Pay Installments. You don't have to collect payments from your customers.

Affirm is responsible for collecting installment payments from your customers. You get paid by Affirm and your payouts are sent to the same bank account that you use for Shopify Payments. Custom payout schedules don't affect Shop Pay Installments payouts.

Learn more aboutreceiving payments through Shopify Payouts.


### How do I view orders made using Shop Pay Installments?

- From your Shopify admin, go toOrders.
- In the search bar, type "Shop Pay Installments".
- Review the list of orders placed using Shop Pay Installments.


### How do I view Shop Pay Installments transactions in my payouts?

- From your Shopify admin, go toSettings.
- ClickPayments.
- In the Shopify Payments section, clickView payouts.
- ClickTransactions.
- ClickMore filters.
- SelectPayment method, and then selectShop Pay Installments.
- ClickDone.


### What happens when a customer returns an item paid for using Shop Pay Installments?

If the customer's refund amount is less than the amount remaining on their Shop Pay Installments balance, then the customer can expect one or both of the following:

- A smaller payment balance on the final payment.
- Less future payments on the remaining loan balance.

If the customer's refund amount is more than the amount remaining on their Shop Pay Installments balance, then the customer can expect to receive the difference as a refund to their original payment method. If the customer requests a refund for an order they've made monthly payments for, then their paid interest isn't refunded. Interest is the cost of borrowing, and isn't refundable.

Learn more aboutrefunding an order.


### Can I edit an order paid with Shop Pay Installments?

No, you can't edit orders that were paid for using Shop Pay Installments. If you need to make changes to an order, then you can refund the original order and create a new order for your customer.


### What happens if I add an item to an existing order?

If you add an item to an existing order made using Shop Pay Installments, then an invoice is created for the outstanding balance and sent to your customer. The customer needs to pay for the outstanding balance in full using a different payment method because additional invoices aren't supported by Shop Pay Installments.


### Which payment methods are accepted?

Shop Pay Installments is available for purchases made using a credit (United States and Canada) and debit card (United States, Canada, United Kingdom). Capital One and Chase credit cards aren't accepted. Your customers that choose a monthly payment option can only pay with a debit card.


### Is Shop Pay Installments available outside of the United States, Canada, and the United Kingdom?

No, Shop Pay Installments is exclusively available for stores based in the United States, Canada, and the United Kingdom who meeteligibility requirements. To access Shop Pay Installments, go to the Shopify Payments settings on your store's Payments page.

In addition, customers must meet specific eligibility requirements, including having a billing address in the United States, Canada, or the United Kingdom and being signed up for Shop Pay.

Shop Pay Installments isn't currently available to stores or customers in countries other than the United States, Canada, and the United Kingdom.

### Getting paid for orders placed using Shop Pay Installments

*Source: https://help.shopify.com/en/manual/payments/shop-pay-installments/getting-paid*


## Getting paid for orders placed using Shop Pay Installments

After you'vecaptured the paymentfor an order placed using Shop Pay Installments, you'll receive full payment for your order within 1 to 3 business days, excluding the fee incurred for using Shop Pay Installments. Your Shop Pay Installments payouts are included withShopify Payments payouts. Affirm is responsible for collecting payments from your customers, and you aren't at risk if your customers stop making payments.

Shop Pay Installments payouts adhere to the same payout schedule that you set for Shopify Payments payouts. If a payout is made over the weekend or on a holiday, then a pending state might appear on your bank statement until the next business day. Learn more aboutShopify Payments payouts schedules.


### View Shop Pay Installments transactions in your Shopify Payments payouts

You receive payment for orders paid using Shop Pay Installments and Shopify Payments transactions in the same payout. To view transactions that were made using Shop Pay Installments, you can filter the transactions on your payouts. Orders captured with Shop Pay Installments that are pending payout won't be visible on the Transactions page until after the order is paid out.

Learn more aboutreceiving payments through Shopify Payouts.


##### Steps:

- From your Shopify admin, go toFinance.
- ClickPayouts.
- ClickView order transactions.
- Click theicon.
- ClickAdd filter.
- Select thePayment methodfilter.
- SelectShop Pay Installments.

From your Shopify admin, go toFinance.

ClickPayouts.

ClickView order transactions.

Click theicon.

ClickAdd filter.

Select thePayment methodfilter.

SelectShop Pay Installments.


### Processing rates and fees for Shop Pay Installments

There's no cost to activate Shop Pay Installments on your store. When a customer uses Shop Pay Installments, you're charged a higher transaction fee because it also includes the standard Shopify Payments processing fee.

You can access information about the specific rates and fees applicable to Shop Pay and Shop Pay Installments from your Shopify admin.


##### Steps:

- From your Shopify admin, go toSettings>Payments.
- In theShopify Paymentssection, clickManage.
- ClickManage payment methods.
- ClickView payment ratesto view the rates that apply to different payment methods, including Shop Pay Installments.

From your Shopify admin, go toSettings>Payments.

In theShopify Paymentssection, clickManage.

ClickManage payment methods.

ClickView payment ratesto view the rates that apply to different payment methods, including Shop Pay Installments.


### Refunding Shop Pay Installments orders

Shop Pay Installments orders are refunded through Shopify Payments. If you issue a refund on an order that was paid for using Shop Pay Installments, then the refunded amount is deducted from your next available payout. Learn more aboutprocessing refunds with Shopify Payments.


##### Note

If a customer requests a refund for an order that was paid for using Shop Pay Installments before August 29, 2025, then their refund might not be processed by deducting from your next available payout. Instead, the bank account associated with your Shopify Payments account might be debited to process the refund.

If the debit fails, then Shopify will recover the funds from your Shopify Payments balance at a later date. You will be notified by email before this occurs, and see this recovery on your Order Transactions page and in a payout as"Installments Balance Recovery."This is a payout adjustment, not a separate bank debit.

You can view these transactions by filtering your Order Transactions page for Shop Pay Installments payment method. If you need an order-level breakdown showing which specific orders contributed to the recovery amount, contact Shopify Support and request a CSV report. This recovery process is temporary and no action is required on your part.


### Managing payment disputes with Shop Pay Installments

If a customer opens a dispute with Affirm on a Shop Pay Installments transaction, then you receive a notification in your Shopify admin and an email stating that a dispute has been opened.

You can manage the dispute process from your Shopify admin by clickingOpen responseon the admin notification or the email that you receive. Shop Pay Installments disputes are managed in the same way that Shopify Payments disputes are managed. Learn more aboutdisputes with Shopify Payments.


### Deactivate Shop Pay Installments

If you no longer want to offer Shop Pay Installments to your customers, then you can deactivate the payment method.


##### Steps:

- From your Shopify admin, go toSettings>Payments.
- In theShopify Paymentssection, clickManage.
- In theShopsection, turn offShop Pay Installments, and then clickSave.

From your Shopify admin, go toSettings>Payments.

In theShopify Paymentssection, clickManage.

In theShopsection, turn offShop Pay Installments, and then clickSave.

### Shop Pay Installments marketing toolkit

*Source: https://help.shopify.com/en/manual/payments/shop-pay-installments/marketing-toolkit*


*This section contains 8 subsection(s)*

### Shop Pay Installments product page banner

*Source: https://help.shopify.com/en/manual/payments/shop-pay-installments/product-banner*


## Shop Pay Installments product page banner

The Shop Pay Installments banner informs customers about their options to pay in installments and is displayed below the price of your product in product pages. The information it displays varies based on the value of the product and the customer's eligibility.

By displaying product page banners, you provide customers with upfront information regarding their estimated loan amount before they proceed to checkout.

If you've installed aShopify themeto your online store after January 31, 2022, then the product banner might already be added to your product pages. After you'veactivated Shop Pay Installments, you should check a product page on your online store for a banner that appears below the price of the product.

Consider adding the Shop sales channel to your Shopify admin to help you manage your brand presence on the Shop App and access features, such as sales insights. Learn more aboutShop.

If the banner isn't already added, then you'll need to manually add the product page banner.


### Manually add the product page banner

If you're comfortable reading and editing theme code, then you canidentify where to make changesandupdate the product form.


#### Identify where to make changes

The code for the banner needs to be included inside every instance of the product form, which will look something like{% form 'product', product .... The product form can be found in various locations depending on your theme, however, the following are common locations:


```
{% form 'product', product ...
```

- product-form.liquid
- featured-product-form.liquid
- product-template.liquid
- product.liquid


```
product-form.liquid
```


```
featured-product-form.liquid
```


```
product-template.liquid
```


```
product.liquid
```


##### Tip

If you're not comfortable reading and editing theme code, then you can have your theme updated for free bysubmitting a request to HeyCarson. HeyCarson is a Shopify Partner agency that's partnered with Shopify to help you update your theme with the Shop Pay Installments product page andcart pagebanners.


#### Update the product form


##### Tip

Before making any changes,duplicate your themeand make changes in the duplicate so that you can more easily revert any changes that you make.


##### Steps:

- From your Shopify admin, go toOnline Store>Themes.
- Find the theme you want to edit, click the…button to open the actions menu, and then clickEdit code.
- Open the relevant file.
- Find the line that contains{% form 'product', product.
- Create a new line directly below and paste the following on that line:

From your Shopify admin, go toOnline Store>Themes.

Find the theme you want to edit, click the…button to open the actions menu, and then clickEdit code.

Open the relevant file.

Find the line that contains{% form 'product', product.


```
{% form 'product', product
```

Create a new line directly below and paste the following on that line:


```
{{ form | payment_terms }}
```

- ClickSave.

- From theShopify app, tap.
- In theSales channelssection, tapOnline Store.
- TapManage themes.
- Find the theme you want to edit, click the…button to open the actions menu, and then clickEdit code.
- Open the relevant file.
- Find the line that contains{% form 'product', product.
- Create a new line directly below and paste the following on that line:


```
{% form 'product', product
```


```
{{ form | payment_terms }}
```

- ClickSave.

- From theShopify app, tap.
- In theSales channelssection, tapOnline Store.
- TapManage themes.
- Find the theme you want to edit, click the…button to open the actions menu, and then clickEdit code.
- Open the relevant file.
- Find the line that contains{% form 'product', product.
- Create a new line directly below and paste the following on that line:


```
{% form 'product', product
```


```
{{ form | payment_terms }}
```

- ClickSave.

The result should look something like the following:


```
{% form 'product', product ... %}
  {{ form | payment_terms }}
  ...
{% endform %}
```

### Activating Shop Pay Installments purchasing power

*Source: https://help.shopify.com/en/manual/payments/shop-pay-installments/purchasing-power*


## Activating Shop Pay Installments purchasing power


##### Note

The Shop Pay Installments purchasing power feature is available only to stores in the United States, and isn't supported on stores using Shop Pay Installments in Canada or the United Kingdom.

The Shop Pay Installments purchasing power feature allows your customers to view their Shop Pay Installments payment options at the beginning of their purchase journey. This feature can help improve your conversion rates and increase the average order value.


### Activate Shop Pay Installments purchasing power

To activate Shop Pay Installments purchasing power, you need to add the following banners:

- Product page banner
- Cart page banner


### Shop Pay Installments purchasing power customer experience

Your customers can check their eligibility and purchasing power for Shop Pay Installments on product pages only for products with a value of at least 150 USD, or when the potential shopping cart value is at least 150 USD.

To check their eligibility for the Shop Pay Installments, a customer goes through the following steps:

- The customer goes to the product page of the product that they want to buy.
- In the Shop Pay Installments product page banner, the customer clicksCheck your purchasing power.
- The customer signs up or logs into their Shop Pay account.
- The customer clicksCheck if you qualifyto check their eligibility for Shop Pay Installments.
- The customer reviews all of the installment payment options that are available to them, and then clicksContinue to checkout.
- The customer chooses the installment payment option at checkout, and then makes their first payment at checkout.

## Third-party payment providers

*Source: https://help.shopify.com/en/manual/payments/third-party-providers*


*This section contains 6 subsection(s)*

### Using Adyen on Shopify

*Source: https://help.shopify.com/en/manual/payments/third-party-providers/adyen-gateway*


## Using Adyen on Shopify

Adyen is a payment gateway for enterprise-level businesses to accept payments. For more information, refer to theGet started with Adyenandconfiguring third-party payment providersguides.

To ensure accurate data management, you can integrate Shopify, including Adyen's payments data, with your Enterprise Resource Planning (ERP) software. This integration ensures smoother data management and synchronization between your systems.


### Ineligible or incompatible features for using Adyen

Certain features are unavailable or incompatible with the Adyen on Shopify integration:

- Local payment methods (LPMs): Not all local payment methods offered by Adyen are available through the Adyen on Shopify integration.
- Shopify Checkout: To use Adyen on Shopify, you need to useShopify Checkout. If you’re on the Shopify Plus plan, then you need toupgrade your checkout.


### Activate Adyen

Before you can activate Adyen, work with your Shopify Sales Representative or Shopify Customer Success Manager to receive approval. After you receive approval, set up an account with Adyen, and then install and activate the payment app. If you don't have an Adyen account when you add the Adyen payment integration to your Shopify store, you can't activate it or process payments.


##### Steps:

- From your Shopify admin, go toSettings>Payments.
- In theShopify Paymentssection, clickManage.
- ClickSwitch to a third-party provider, and then clickSwitch to a third-party provideragain to confirm.
- ChooseAdyen Payments - Credit Cardsfrom the list of available payment providers.
- ClickManage account.
- If required, then allow the Adyen payment extension to access and modify your store's data.
- From theAdyen Payment Configurationpage, select the Adyen account that you want to use with your Shopify store.
- Follow the instructions on the AdyenCustomer Areatoinstall the Adyen payments app for Shopify and test your integration.

From your Shopify admin, go toSettings>Payments.

In theShopify Paymentssection, clickManage.

ClickSwitch to a third-party provider, and then clickSwitch to a third-party provideragain to confirm.

ChooseAdyen Payments - Credit Cardsfrom the list of available payment providers.

ClickManage account.

If required, then allow the Adyen payment extension to access and modify your store's data.

From theAdyen Payment Configurationpage, select the Adyen account that you want to use with your Shopify store.

Follow the instructions on the AdyenCustomer Areatoinstall the Adyen payments app for Shopify and test your integration.


### Reconciling orders when using Adyen

When an order is paid for using Adyen, Shopify sends a merchantReference number, a unique identifier, to Adyen for the transaction. You can use this number to reconcile orders when using Adyen. The merchantReference number consists of the Shopify store ID and the payment ID. . This merchantReference number consists of two parts: the Shopify store ID and the payment ID.

For example, the merchantReference number might display as '12345-67890'. In this example, '12345' is the Shopify store ID and '67890' is the payment ID. The payment ID for a transaction is displayed in theorder timelinein your Shopify admin.

To reconcile transactions, you cansearch your Shopify adminusing the payment ID part of the merchantReference number. The search function returns the order associated with the payment ID.

When using the order timeline and payment ID to reconcile orders with transactions in Adyen, consider the following information:

- Finding an order's authorization key:  The authorization key is no longer updated on the order timeline in your Shopify admin when a transaction is completed using Adyen. To retrieve the authorization key of an order, you must refer to your Adyen account.
- Pending payment status:  Payments might take multiple days to process and if a response isn't received from the payment provider, then payments might display asPending. When the payment status changes toPaid, you can fulfill the order.
- Expired payment status: If the payment status changes toExpired, then you need to confirm that the payment wasn't received in your Adyen account before requesting payment from your customer again. The payment status changes to "Expired" to indicate that it wasn't possible to process the payment.


### Adyen support and resources

Knowing who to contact for support, either Shopify or Adyen, can improve your experience and help you get answers faster when using Adyen on Shopify.


#### Shopify Support responsibilities

For general assistance with the Adyen integration on Shopify, including help with setup, configuration, and troubleshooting common issues, the Shopify Support team is your first point of contact. Shopify Support can assist with the following issues:

- Requesting access and activating the Adyen payment gateway on Shopify
- Technical issues related to the Adyen payment gateway on Shopify.
- Troubleshooting integration problems.
- Guidance on configuring and managing Adyen settings within Shopify.


#### Adyen Support responsibilities

For issues that are specific to your Adyen account, you should contact Adyen Support directly atsupport@adyen.com. This includes the following types of inquiries:

- Account verification and merchant onboarding.
- Compliance with regulations.
- Pricing and processing rates.
- Payout schedules, failed payouts, and other payout-related questions.
- Fraud prevention strategies and tools.
- Management of chargebacks and disputes.
- Detailed reporting and reconciliation needs.


#### Resources

To learn more about Adyen and its integration with Shopify, you can refer to the following resources:

- Get started with Adyen
- Adyen Knowledge Help Center
- Adyen payments glossary
- Adyen payment extension for Shopify

### Configuring third-party payment providers

*Source: https://help.shopify.com/en/manual/payments/third-party-providers/configuring-providers*


## Configuring third-party payment providers

If you're not usingShopify Paymentsand you want to accept credit cards, then you can choose from over 100credit card payment providersfor your Shopify store.

You can activate or change a payment provider from thePaymentspage of your Shopify admin. Depending on the requirements of the payment provider, you might be required to submit and verify your bank account information with them so that your store can complete transactions. Contact your payment provider to confirm whether or not you can accept payments from your customers before providing your bank account information.


##### Grow your business

If you need help setting up a third-party payment provider, then you can hire a Shopify Partner.
Learn more abouthiring a Shopify Partner.


### Activate a credit card payment provider

You can have only one credit card payment provider activated at a time. If you already have a provider activated, then you canchange your credit card payment provider.


##### Note

Only thestore ownercan add a payment provider.


##### Steps:

- From your Shopify admin, go toSettings>Payments.
- Do one of the following:If you have Shopify Payments active, then in theShopify paymentssection, clickManage. At the bottom of the page, clickSwitch to a third-party provider, and then clickSwitch to a third-party provideragain to confirm.If you don't have Shopify Payments active, then in theShopify paymentssection, clickSee all other providers.If Shopify Payments isn't available in your country, then in thePayment providerssection, clickChoose a provider.
- Select the provider that you want to use from the list.
- Enter your account credentials for the provider that you selected.
- ClickActivate.
- ClickSave.

From your Shopify admin, go toSettings>Payments.

Do one of the following:

Select the provider that you want to use from the list.

Enter your account credentials for the provider that you selected.

ClickActivate.

ClickSave.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- Do one of the following:If you have Shopify Payments active, then in theShopify paymentssection, tapManage. At the bottom of the page, tapSwitch to a third-party provider, and then tapSwitch to a third-party provideragain to confirm.If you don't have Shopify Payments active, then in theShopify paymentssection, tapSee all other providers.If Shopify Payments isn't available in your country, then in thePayment providerssection, tapChoose a provider.
- Select the provider that you want to use from the list.
- Enter your account credentials for the provider that you selected.
- TapActivate.
- TapSave.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

Do one of the following:

Select the provider that you want to use from the list.

Enter your account credentials for the provider that you selected.

TapActivate.

TapSave.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- Do one of the following:If you have Shopify Payments active, then in theShopify paymentssection, tapManage. At the bottom of the page, tapSwitch to a third-party provider, and then tapSwitch to a third-party provideragain to confirm.If you don't have Shopify Payments active, then in theShopify paymentssection, tapSee all other providers.If Shopify Payments isn't available in your country, then in thePayment providerssection, tapChoose a provider.
- Select the provider that you want to use from the list.
- Enter your account credentials for the provider that you selected.
- TapActivate.
- Tap✓.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

Do one of the following:

Select the provider that you want to use from the list.

Enter your account credentials for the provider that you selected.

TapActivate.

Tap✓.


##### Note

Before you use Shopify Payments, review the following requirements:

- Shopify Payments is only available to stores that operate in certain countries and regions. Learn more aboutwhich countries and regions are supported.
- To use Shopify Payments, you must secure your account by setting up two-step authentication. Learn more aboutsetting up two-step authenticationandaccount security in general. If you decide to deactivate two-step authentication in the future, then you expose your account and financial information to potential criminal attacks.


### Change your credit card payment provider


##### Note

Only thestore ownercan change the payment provider.


##### Steps:

- From your Shopify admin, go toSettings>Payments.
- ClickChoose another provider.
- Select the provider that you want to use from the list.
- Enter your account credentials for the provider that you selected.
- ClickActivate.
- ClickSave.

From your Shopify admin, go toSettings>Payments.

ClickChoose another provider.

Select the provider that you want to use from the list.

Enter your account credentials for the provider that you selected.

ClickActivate.

ClickSave.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- TapChoose another provider.
- Select the provider that you want to use from the list.
- Enter your account credentials for the provider that you selected.
- TapActivate.
- TapSave.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

TapChoose another provider.

Select the provider that you want to use from the list.

Enter your account credentials for the provider that you selected.

TapActivate.

TapSave.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- TapChoose another provider.
- Select the provider that you want to use from the list.
- Enter your account credentials for the provider that you selected.
- TapActivate.
- Tap✓.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

TapChoose another provider.

Select the provider that you want to use from the list.

Enter your account credentials for the provider that you selected.

TapActivate.

Tap✓.

The payment provider that you selected will now be active on your store.

When you change your payment provider, your previous provider will be removed from your payment settings, but is available if you need it for cases such as order returns. If you want to process returns for orders placed using your previous payment provider, then don't remove your account credentials from thePaymentspage of your Shopify admin before switching providers.


### Updating a third party payment provider

If you're currently using a third party payment provider, then you might need to update the connection between the provider and your Shopify account. Learn more aboutupdating your payment provider.


### Adding a payment provider using ActiveMerchant

Previously, it was possible to integrate a payment gateway with Shopify usingActiveMerchant. Though this method is no longer used to integrate payment gateways with Shopify, theGitHub projectis still free and available to developers who want to use it with other projects.

### Understanding payment gateway availability

*Source: https://help.shopify.com/en/manual/payments/third-party-providers/payment-gateway-availability*


## Understanding payment gateway availability

When setting up payments on your Shopify store, it's important to select payment gateways and providers that are compatible and available in your geographical location. Given the diversity and specifics of regional and global payment solutions, frequent updates, and changes, it is crucial to refer directly to Shopify's comprehensive and updated listings.

Always use the Shopify payment gateways page as your primary resource for up-to-date and precise information about which payment solutions are available for your Shopify store. This page is regularly maintained and updated to reflect the latest options, ensuring you have access to the best tools for managing your store's payments effectively.


### Understanding payment gateway availability

You canfilter available payment providersby country or region to find detailed and updated information about which payment gateways are available in your store's location.


##### Steps:

- Go toShopify's payment gatewayspage.
- Choose your location using the filter.
- View the list of available payment gateways for your selected location.


### Stripe availability in Shopify Payments regions

Shopify Payments is the only payment gateway designed and operated by Shopify. If it'ssupported in the countrywhere your business is located, then Stripe won't be available for you to activate. This is because Stripe is Shopify Payments' banking partner. With Shopify Payments, you get the payment processing reliability of Stripe, in addition to the competitive advantages of a gateway that is both designed with Shopify merchants in mind, and fully integrated with our ecommerce features. Using a third-party payment gateway like Stripe means that you'd have to reconcile payment reporting and management between two platforms.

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
- Displaying payment options on thePOS idle screen.
- Exemption fromthird-party transaction fees.
- Full compatibility withpricing in local currencies.
- Full Shopify Payments gateway troubleshooting and management assistance from Shopify Support.
- Management ofChargebacks in the Shopify admin.
- Management ofPayouts in the Shopify admin.
- Payout data inShopify Analytics.

If you're in a Shopify Payments supported country and are in violation ofShopify Payments Terms of Service, then you can contact Shopify Support to request your eligibility be reviewed for enabling Stripe instead of Shopify Payments.


### FAQ


#### How can I find out if a specific payment provider is supported in my country?

While specific details about each payment provider’s availability can vary, the best source for accurate and real-time updates is theShopify payment gateways page.


#### Are new payment gateways frequently added to Shopify?

Yes, Shopify consistently updates its list of available payment gateways to include new options and geographic expansions. Always check theShopify payment gateways pagefor the most recent updates and additions.


#### What should I do if the payment gateway I want isn't listed for my region?

If a desiredpayment gateway isn't listed for your region, then it might not be supported by Shopify at this time. You can consider alternative payment gateways that are listed as available in your region.


#### How do I set up a new payment gateway on my Shopify store?

Refer toConfiguring third-party payment providersfor detailed instructions on how to set up a new payment gateway on your Shopify store.

### Authorize.net payment provider

*Source: https://help.shopify.com/en/manual/payments/third-party-providers/set-up-authorize-net*


## Authorize.net payment provider


##### Note

Authorize.net is available to stores only in certain countries. For a list of supported countries, refer topayment information by country or region

Authorize.netis a payment provider that lets you accept credit card payments on your Shopify store.


### Set up Authorize.net on your store


##### Note

Authorize.net is available as a payment app in thePaymentssection of yourShopify admin. The Authorize.net payment app can't process draft orders or upsell offers. If you want to use these features with Authorize.net, then you must contact Shopify Support to use the legacy integration of the Authorize.net gateway. Learn more aboutUpdating a third party payment provider.

Before you can activate Authorize.net to accept credit and debit card payments, you must deactivate test mode.


#### Deactivate test mode for Authorize.net

When you open an Authorize.net account, your gateway is in test mode by default. Authorize.net's test servers aren't compatible with Shopify, so you need to disable test mode for your Authorize.net account before you can start accepting payments.


##### Steps:

- From your Shopify admin, go toSettings>Payments.
- Log into the Merchant Interface athttps://account.authorize.net/.
- SelectSettingsunderAccountin the main menu.
- In theSecurity Settingssection, clickTest Mode.
- To disable test mode for your account, clickTurn Test OFF.

From your Shopify admin, go toSettings>Payments.

Log into the Merchant Interface athttps://account.authorize.net/.

SelectSettingsunderAccountin the main menu.

In theSecurity Settingssection, clickTest Mode.

To disable test mode for your account, clickTurn Test OFF.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- Log into the Merchant Interface athttps://account.authorize.net/.
- SelectSettingsunderAccountin the main menu.
- In theSecurity Settingssection, tapTest Mode.
- To disable test mode for your account, tapTurn Test OFF.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

Log into the Merchant Interface athttps://account.authorize.net/.

SelectSettingsunderAccountin the main menu.

In theSecurity Settingssection, tapTest Mode.

To disable test mode for your account, tapTurn Test OFF.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- Log into the Merchant Interface athttps://account.authorize.net/.
- SelectSettingsunderAccountin the main menu.
- In theSecurity Settingssection, tapTest Mode.
- To disable test mode for your account, tapTurn Test OFF.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

Log into the Merchant Interface athttps://account.authorize.net/.

SelectSettingsunderAccountin the main menu.

In theSecurity Settingssection, tapTest Mode.

To disable test mode for your account, tapTurn Test OFF.


#### Activate Authorize.net in Shopify

After you disable test mode, you can activate Authorize.net in your Shopify admin.

- From your Shopify admin, go toSettings>Payments.
- Take one of the following actions:If you have Shopify Payments activated, then complete the following steps:In theShopify paymentssection, clickManage.ClickManage payment methods.ClickDeactivate Shopify Payments.ClickSee all other providers.If you don't have Shopify Payments activated, then in theShopify paymentssection, clickSee all other providers.If Shopify Payments isn't available in your country, then in thePayment providerssection, clickChoose a provider.
- In thePayment providerssection, select Authorize.net from the list of providers.
- ClickInstall.
- ClickConnect to Authorize.net.
- Enter your Authorize.net credentials, and then clickActivate.
- ClickSave.

From your Shopify admin, go toSettings>Payments.

Take one of the following actions:

In thePayment providerssection, select Authorize.net from the list of providers.

ClickInstall.

ClickConnect to Authorize.net.

Enter your Authorize.net credentials, and then clickActivate.

ClickSave.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- Take one of the following actions:If you have Shopify Payments activated, then complete the following steps:TapManage payment methods.TapDeactivate Shopify Payments.TapSee all other providers.If you don't have Shopify Payments activated, then in theShopify paymentssection, tapSee all other providers.If Shopify Payments isn't available in your country, then in thePayment providerssection, tapChoose a provider.
- In thePayment providerssection, select Authorize.net from the list of providers.
- TapInstall.
- TapConnect to Authorize.net.
- Enter your Authorize.net credentials, and then tapActivate.
- TapSave.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

Take one of the following actions:

In thePayment providerssection, select Authorize.net from the list of providers.

TapInstall.

TapConnect to Authorize.net.

Enter your Authorize.net credentials, and then tapActivate.

TapSave.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- Take one of the following actions:If you have Shopify Payments activated, then complete the following steps:TapManage payment methods.TapDeactivate Shopify Payments.TapSee all other providers.If you don't have Shopify Payments activated, then in theShopify paymentssection, tapSee all other providers.If Shopify Payments isn't available in your country, then in thePayment providerssection, tapChoose a provider.
- In thePayment providerssection, select Authorize.net from the list of providers.
- TapInstall.
- TapConnect to Authorize.net.
- Enter your Authorize.net credentials, and then tapActivate.
- TapSave.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

Take one of the following actions:

In thePayment providerssection, select Authorize.net from the list of providers.

TapInstall.

TapConnect to Authorize.net.

Enter your Authorize.net credentials, and then tapActivate.

TapSave.


### Use Authorize.net in test mode

If you want to use Authorize.net in test mode, then you need tosign up for an Authorize.net sandbox account. After you sign up for a sandbox account, you need to set up test mode in your Shopify admin.


##### Steps:

- From your Shopify admin, go toSettings>Payments.
- In theAuthorize.netsection, clickEdit:
- CheckUse test modeand enter your sandbox credentials:
- ClickSave.

From your Shopify admin, go toSettings>Payments.

In theAuthorize.netsection, clickEdit:

CheckUse test modeand enter your sandbox credentials:

ClickSave.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- In theAuthorize.netsection, tapEdit:
- CheckUse test modeand enter your sandbox credentials:
- TapSave.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

In theAuthorize.netsection, tapEdit:

CheckUse test modeand enter your sandbox credentials:

TapSave.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapPayments.
- In theAuthorize.netsection, tapEdit:
- CheckUse test modeand enter your sandbox credentials:
- Tap✓.

From theShopify app, tap>Settings.

In theStore settingssection, tapPayments.

In theAuthorize.netsection, tapEdit:

CheckUse test modeand enter your sandbox credentials:

Tap✓.

You can now test your Authorize.net configuration by making a purchase on your store using one of theAuthorize.net test card numbers.


### Authorize.net Troubleshooting


#### Refund fails because of required field

When you refund an order in Shopify that was paid with Authorize.net, you might receive an error message such asBill To Last Name is required. This message means that one or more fields on your Authorize.net hosted payment form are set torequired, which causes an error with Shopify orders. Before you can refund the order in Shopify, you need to go to the Hosted Payment Form in your Authorize.net account and set all the fields to not required. To find instructions for setting fields on your Hosted Payment Form, search theAuthorize.net Support center.


```
Bill To Last Name is required
```


```
required
```


### Where to find support for payments

You can contact your payment provider for support from thePaymentssection in your Shopify adminSettings.

- From your Shopify admin, go toSettings>Payments.
- Choose the payment provider you want to contact:

From your Shopify admin, go toSettings>Payments.

Choose the payment provider you want to contact:

- For your credit card payment provider, clickManage.
- For additional payment methods, click the name of the provider.

- ClickMore actions>Contact provider.
- Enter your message, and then clickSend.


##### Note

Support forActiveMerchant payment providerscan either be found on their website, or using the link provided in theirAboutsection.

### Updating a third party payment provider

*Source: https://help.shopify.com/en/manual/payments/third-party-providers/updating-third-party-providers*


## Updating a third party payment provider


##### Note

Starting July 7, 2025, some third party credit card integrations require you to update your third party payment method, or choose a new payment provider. From this date, if you don't update your third party payment provider or choose a new payment provider, then you won't be able to process new payments. If you receive a notification in thePaymentssection of your Shopify admin, then you must update your third party payment method to continue accepting payments. Most third party providers have created new integrations of their payment gateway, but if your current provider isn’t offering an update to their integration, then you must choose a new payment provider.

The method used to integrate third party providers with the Shopify platform is being updated in order to provide you with continuous service. If you’re using a third party payment provider and have not completed an update yet, then you receive a notification and a banner in your admin explaining that you need to update the integration to continue.

Most payment providers have new integrations that you can easily connect to your Shopify account. If you’re using a payment provider that doesn't offer an updated integration, then you must select a new payment provider.


### Considerations when updating a third party payment provider

When updating your third party payment provider, you should take the following into consideration:

- Third-party apps and tools: Minimal impact to third-party apps and tools is expected when you update your payment provider. It's recommended that you test any apps or tools - for example, subscription apps or enterprise resource planning (ERP) tools - that you're using to manage your payment processing to ensure no updates or changes are required.
- Support: Depending on the issue you encounter, support is provided by either Shopify or your payment provider:
- Installing, upgrading, or selecting a payment provider- you can contact Shopify Support.
- Questions about the payment provider’s integration and features- you can contact your payment provider.
- Performing the update: You should update your payment provider during off-peak hours and when staff are available to check the payment provider update completes successfully. If you have a test store, then it’s recommended that you test your payment provider integration on your test store, before installing the payment app on a live store.


### Update a payment provider

​​If the third party provider that you use to accept credit card payments has a new integration available, then you must re-connect your payment account with your Shopify store by installing their payment app. You receive a notification and banner in your Shopify admin stating that you must update your payment provider, so that you can begin the process.


##### Steps:

- From the banner or notification in your Shopify admin, clickUpdate.
- On the payment gateway page, clickInstall.
- On the payment gateway settings page, clickManage Account.
- Follow the instructions on your third party payment providers site to complete the installation.

If your payment provider updates successfully, then the banner stating that you must update your payment provider no longer displays in your Shopify admin. If the banner remains on your Shopify admin after you complete the process of updating your payment provider, then the process wasn't completed successfully and you must attempt to update the payment provider again.


### Reconciling orders when using a third party payment app

To reconcile orders on your third party payment account, you can use thepayment IDfrom theorder timeline. The payment ID of an order is a unique identifier that allows you to match an order in your Shopify admin, with the transaction in your payment provider account.

You can find the payment ID of an order in the order timeline, in thePayment was processedsection and theInformation from the gatewaysubsection. When using the order timeline to match orders in your Shopify admin with transactions in your payment provider account, consider the following information:

- Only the payment ID is sent to your payment provider: You can’t use the Order number or Order ID to match orders in your Shopify admin with transactions in your payment provider account. You can reconcile orders only using the payment ID as this is the only unique identifier sent to your Shopify admin from your payment provider.
- Finding an order's authorization key: The authorization key is no longer updated on the order timeline in your Shopify admin when a transaction is completed using a third party payment provider. To retrieve the authorization key of an order, you must refer to your third party payment provider account.
- Pending payment status: Payments might take longer than expected to process. If a response isn't received from the payment provider, then a payment might display asPending. When the payment status changes toPaid, you can fulfill the order.
- Expired payment status: If the payment status changes toExpired, then you need to confirm that the payment wasn't received in your payment partner account before requesting payment from your customer again. The payment status changes toExpiredto indicate that it wasn't possible to process the payment.

## Troubleshooting payment gateways

*Source: https://help.shopify.com/en/manual/payments/troubleshooting*


## Troubleshooting payment gateways

This section lists some common issues related to your store's payment systems and provides links to troubleshooting steps.


### Troubleshoot a customer's checkout

If a customer experiences payment errors when they try to checkout, then you can view theabandoned checkout historyor theorder timelinefor more details.


### Troubleshoot Shopify Payments

If you're having trouble connecting your bank account to Shopify Payments, then reviewInformation requirements for Shopify Payments. If you experience issues with the gateway after setup, then review theShopify status pageto confirm if there are any current outages.

If your Shopify Payments account is on hold, then review the banner message on the homepage of your Shopify admin for next steps and have the Shopify store owner check their email address.


### Basic troubleshooting for third-party payment gateways

If you experience issues connecting your third-party payment gateway, then try the following troubleshooting steps:

- Verify the account credentials- Most third-party payment gateways require only an account ID and some form of password or security key to be entered into Shopify's settings. Many issues can be caused by from these values being incorrect, so it's important to make sure the values are accurate.
- Check for additional setup steps- Third-party payment gateways can provide additional setup instructions. To complete any additional steps, go to the third-party provider's page. Learn more aboutconfiguring third-party payment providers.
- Contact your payment gateway- Most of the settings for your gateway are within your third-party payment gateway account, not your Shopify admin. Contact their support to make sure that the settings are configured correctly to connect with your Shopify account and that any test mode settings have been deactivated.


### Third-party payment gateway or services


#### Amazon Pay

For resolutions to Amazon Pay issues, visitActivate Amazon PayinAmazon Pay.


#### Apple Pay

For resolutions to Apple Pay issues, visitTroubleshootinginApple Pay.


#### Authorize.net

For resolutions to Authorize.net issues, visitAuthorize.net TroubleshootinginSet up Authorize.net.


#### Google Pay

For resolutions to Google Pay issues, visitTroubleshootinginGoogle Pay.


#### iDEAL (through Mollie)

For resolutions to iDEAL issues, visitiDEAL payments.


#### PayPal

For resolutions to PayPal issues, visitCommon issuesinPayPal Express Checkout.


### Where to find support for payments

You can contact your payment provider for support from thePaymentssection in your Shopify adminSettings.

- From your Shopify admin, go toSettings>Payments.
- Choose the payment provider you want to contact:

From your Shopify admin, go toSettings>Payments.

Choose the payment provider you want to contact:

- For your credit card payment provider, clickManage.
- For additional payment methods, click the name of the provider.

- ClickMore actions>Contact provider.
- Enter your message, and then clickSend.


##### Note

Support forActiveMerchant payment providerscan either be found on their website, or using the link provided in theirAboutsection.

## Subscriptions

*Source: https://help.shopify.com/en/manual/products/purchase-options/subscriptions*


*This section contains 7 subsection(s)*

### Considerations and payment gateways for subscription products

*Source: https://help.shopify.com/en/manual/products/purchase-options/subscriptions/considerations*


## Considerations and payment gateways for subscription products

Learn about requirements and considerations for using subscription products on your store.

If you have a subscription app installed, then subscription information becomes available in the following areas of your Shopify admin:

- Customers list
- Customer profiles
- Product page
- Discounts
- Orders list
- Analytics

Products with subscription options also display additional information to your customers on your online storefront's product pages andcheckout.

To view information about your subscriptions in your Shopify admin, you must be using asubscription app from the Shopify App Store, such as the free first-partyShopify Subscriptionsapp.

You can track subscription data in select reports. To view the data, you need toadd thePurchase optionfilter or column. Subscription data is available in allsales reports.


### Considerations for subscription products

Review the following considerations for using subscription products on your store:

- Subscription products are supported only on theonline store,Shopify POS,Shop, andcustom storefrontsales channels.
- Automatic discounts that you create in theDiscountssection of your Shopify admin can be applied to subscription orders, ensuring that each order receives the specified discount.
- Shopify Scriptsthat apply discounts to subscription costs or shipping rates apply only to the first payment.
- Gift cards that are used to pay for subscriptions apply only to the first payment.
- Subscriptions can't be used withdraft orders.
- You must use one of thesupported payment gatewaysfor subscriptions.
- Customers can't uselocal payment methodsto purchase subscriptions.
- Customer payment information isstored securelyby Shopify. You can't access your customers' full credit card information after it's been entered.
- Customers are billed for their purchase the day after the subscription is due at 10:00 am in your store's local time.
- You can use shipping and delivery options to deliver subscription orders, includinglocal deliveryandpickup in store.
- Theorder edits APIdoesn't support subscriptions.
- Bundles aren't compatible with theShopify Subscriptionsapp.
- Users require a role with theapps and sales channels store permissionto access subscription app.


### Supported subscription product payment gateways

To use third-party subscription apps, your store must use one of the following payment gateways:

- Shopify Payments
- PayPal Express
- Authorize.net
- Adyen
- Stripe

Payment gateway availability varies by region and terms of service.


#### Shopify Payments

Consider the following benefits and limitations of using Shopify Payments with third-party subscription apps:

- Automatic card updatesreduce payment failures or declines, especially when customers receive new cards.
- Customers can useaccelerated checkouts, such as Shop Pay, Apple Pay, Google Pay, or PayPal, to purchase subscriptions.
- Customers can use only Shop Pay on some stores.
- Apple Pay support for subscriptions is limited to Visa and Mastercard.


#### PayPal Express

Consider the following benefits and limitations of using PayPal Express with third-party subscription apps:

- Customers can use the PayPal Express gateway and PayPal as a wallet option.
- Third-party transaction fees are charged if Shopify Payments isn't activated on your store.


#### Authorize.net

Consider the following benefits and limitations of using Authorize.net with third-party subscription apps:

- PayPal is the only wallet option available to customers. Google Pay and Apple Pay aren't supported.


#### Stripe

Consider the following benefits and limitations of using Stripe with third-party subscription apps:

- Available only to select merchants.
- You might be able to use Stripe as a wallet option if your store can't use Shopify Payments.


### Card auto updater for Shopify Payments

When a customer's card expires or is replaced, automatic card updates might be supported for Shopify Payments or other payment gateways.


#### Shopify Payments integration

- Automatic card updates: Shopify Payments collaborates with major card networks to automatically update saved card details when customers receive new cards.
- Benefits:Reduces the likelihood of payment failures or declines.Minimizes the need for you to collect new card details when a card is replaced.
- Availability: Automatic card updates are widely supported in the United States for major card networks, with international support varying.


#### Other supported payment gateways

If you use another supported gateway, then you might need customers to update their payment details manually to continue being charged. You should confirm with your payment gateway whether you can automatically receive updated payment details from major card networks.


### Recurring shipments

When your customer selects an available shipping method on an order that includes subscriptions, that shipping method applies to the initial delivery of any subscriptions in the order as well as any one-time purchases. After the initial delivery, recurring shipments for subscriptions revert to the default shipping method for subscriptions.

When an order includes subscriptions, theShipping methodsection includes the following additional sections:

- TheFirst shipmentsection, where customers can select a shipping method for their order. This selection applies to the initial delivery of all items in the order, including subscriptions and one-time purchase items.
- TheRecurring paymentssection, which displays the shipping method, transit time, cost, and delivery frequency for each recurring shipment included in the order.

Your customers can choose fromall available shipping ratesthat apply to the products in their order for the initial delivery.

The initial delivery shipping rate depends on whether the order contains only subscriptions, or both subscriptions and one-time purchase items, and on the origin of the shipping methods that apply to subscriptions. Consider the following factors:

- If youcreated shipping profiles in your Shopify adminfor your subscriptions, then a single shipping rate applies to the entire order.
- If you created shipping profiles in your third-party subscriptions app, then the shipping rate is applied based on the following factors:When the order contains a combination of subscriptions and one-time purchases, the app's shipping rate is added to the customer's selected shipping rate for the one-time purchases.When the order contains subscriptions only, the third-party app's shipping rate applies to the order.

After the initial delivery, recurring shipments default to the least expensive available shipping method. Recurring shipments are billed and fulfilled separately, even if they have overlapping delivery dates. The delivery frequency of a recurring shipment excludes the estimated delivery window of the shipping method. For example, if a subscription ships on the 15th day of the month, and the shipping method has a 5-day delivery time, then the customer will receive their order in 19 days.

If your subscription delivery frequency is set to a specific day of the week or month, then the initial delivery still ships on that day of the week regardless of the order shipping method that was selected. For example, if your customer places an order on the first day of the month that includes a subscription that ships on the 15th day of every month, and selects an express 2-day shipping method, then the subscription ships on the 15th day of the month. The initial delivery ships with the express shipping method on the 15th, followed by recurring shipments with the default subscription shipping method.


#### Example of a checkout with subscriptions

For example, your store sells travel mugs and whole bean coffee by the pound. Your customers can purchase whole bean coffee by the pound as a one-time purchase, or as a subscription. You don't ship subscriptions on specific days of the week or month.

Your customer adds the following products to their cart:

- a coffee mug
- a pound of coffee to be delivered every 2 weeks

The customer proceeds to the checkout, which displays the following shipping methods in theFirst Shipmentsection:

- anExpressmethod with a 1–2 day delivery time for $20 USD
- aStandardshipping method with a 5–8 day delivery time for $10 USD

The customer broke their favorite travel mug, and wants to get a replacement as soon as possible, so they chooseExpressshipping. They're charged $20 USD for the entire order.

In theRecurring Paymentssection, the customer can review the following shipping information for the pound of coffee in their order:

- theStandardshipping method and5 to 8 business daysdelivery time
- that the cost of the initial delivery isIncluded, followed by a $10 USD charge every 2 weeks

The customer receives both the travel mug and a pound of coffee in 2 days, because the initial delivery shipping method wasExpressand your store doesn't ship subscriptions on a specific day of the month. Two weeks after placing their first order, they're charged $10 USD for the next pound of coffee, and then receive it after 5 days because the default least expensive shipping method wasStandard.


### Customer checkout experience

If an order includes subscriptions, then the following additional information displays on the checkout:

- Delivery frequency displays under each subscription line item.
- TheShipping methodsection displays a shipping selection for the initial delivery, as well as additional information for the recurring shipments of subscriptions.
- The checkout displays a purchase option agreement. By proceeding to payment or reviewing their order, your customer confirms that they understand that they're purchasing a subscription.
- If theRequire a confirmation stepsetting is checked inSettings>Checkout, then the order review page displays a notice reminding the customer that their order contains recurring charges for their subscriptions.


#### Non-editable checkout wording for subscription purchases

If your store is on any plan other than Plus, then you can't remove or edit the following text that displays on the customer checkout for orders that contain subscription purchases. This wording can be found in theCheckout & systemsection in yourtheme content editor.


```
{{ cancelled }}
```


```
<a class="link--small" data-modal="true" data-title-text="{{ subscription_policy }}" href="{{ policy_href }}">cancelled</a>
```


```
<a class="link--small" data-modal="true" data-title-text="{{ cancellation_policy }}" href="{{ policy_href }}">cancellation policy</a>
```


```
{{ cancellation_policy_label }}
```


```
<a class="link--small" data-modal="true" data-title-text="{{ subscription_policy }}" href="{{ policy_href }}">cancellation policy</a>
```


```
{{ cancellation_policy_label }}
```


```
{{ count }}
```


```
{{ total_price }}
```


```
{{ interval }}
```


```
{{ total_price_with_discount }}
```


```
{{ recurring_total }}
```


```
{{ total_price }}
```


```
{{ count }}
```


```
{{ total_price }}
```


```
{{ total_price }}
```


```
{{ interval }}
```


### Subscription analytics

You can track subscription data in select reports. To view the data, you need toadd thePurchase optionfilter or column. Subscription data is available in allsales reports.


### Uninstalling a subscriptions app

If you uninstall a subscription app, then any subscription data, excluding subscription contracts and customer payment information, that you've created in the app is deleted after 48 hours. If the app has a backup mechanism in place, then you can restore this data at a later date.

### Managing subscriptions in your Shopify admin

*Source: https://help.shopify.com/en/manual/products/purchase-options/subscriptions/manage-subscriptions*


*This section contains 4 subsection(s)*

### Incorporating subscriptions into your e-commerce business strategy

*Source: https://help.shopify.com/en/manual/products/purchase-options/subscriptions/model-types*


## Incorporating subscriptions into your e-commerce business strategy

Subscriptions offer customers a convenient, personalized, and cost-effective way to purchase desired items regularly, which can transform one-time customers into loyal customers. There are various subscription business models available, each catering to different customer needs and preferences.


### Benefits of subscriptions

Subscriptions can offer predictable revenue, increased customer loyalty, and opportunities for cross-selling and upselling:

- Predictable revenue: Streamline sales forecasting and inventory planning.
- Increase customer loyalty: Repeat customers spend more and are more cost-effective to retain.
- Upsell and cross-sell:Regular engagement makes it easier to personalize experiences and market additional products to customers.


### Set up subscriptions

You can set up subscription products on your store in either of the following ways:

- Choose from Shopify’s collection of checkout-integratedsubscription apps, including the free first-partyShopify Subscriptions app.
- Build a custom solution using thesubscription API. This option requires experience in using APIs.


### Subscription billing models

Consider one of the following billing models for your subscriptions:

- Pay-as-you-go: Customers pay on an ongoing basis. For example, monthly or bi-weekly.
- Pre-paid: Customers can make a one-time advance payment for a set number of months.


### Subscription business model types

Refer to the Shopify blogUnlock Recurring Revenue with a Subscription Business Modelto learn more about the benefits of a subscription business model, choosing the right subscription business model, tips for making the subscription business model work for you, and how to start your own subscription business.

### Setting up subscriptions

*Source: https://help.shopify.com/en/manual/products/purchase-options/subscriptions/setup*


## Setting up subscriptions

Before you complete any of the set up steps in your Shopify admin, you need to follow the setup instructions in your chosensubscription app from the Shopify App Store, such as the free first-partyShopify Subscriptions app.

After you set up your subscription app, you need to set up subscriptions on your products, and add asubscription cancellation policy.


### Subscription products


##### Note

Subscription-only products without a one-time purchase option can be sold only on the Online store sales channel.

If a product or any of its variants have a subscription applied to it, then its subscription details are displayed in thePurchase optionssection on the product details page of your Shopify admin.

You can limit your subscription products to being sold only as a subscription, or you can activate both subscription and one-time purchases.


##### Steps:

- From your Shopify admin, go toProducts.
- Click the product that you want to manage the subscription of.
- Select whether to sell the product as a subscription only:To sell the product as a subscription only, checkOnly sell this product as a subscription.To sell the product as one-time purchases as well as subscriptions, uncheckOnly sell this product as a subscription.

From your Shopify admin, go toProducts.

Click the product that you want to manage the subscription of.

Select whether to sell the product as a subscription only:


### Adding a subscription policy

If you have set up a subscription, then a new purchase options cancellation policy is added to your store automatically. This policy is linked in the checkout footer as a subscription policy. If the policy in your Shopify admin settings is empty, then a generated template is displayed to customers.Add or edit your store policiesto update the subscription policy that's displayed to your customers.

### Shopify Subscriptions

*Source: https://help.shopify.com/en/manual/products/purchase-options/subscriptions/shopify-subscriptions*


*This section contains 9 subsection(s)*

### Filtering and editing your reports

*Source: https://help.shopify.com/en/manual/reports-and-analytics/shopify-reports/report-types/custom-reports/filter-and-edit*


## Filtering and editing your reports

You can filter your reports to display the specific information that you need. You can also add or remove columns in your reports using theMetricsandDimensionsmenus in the configuration panel.

Any filters or edits that you apply are temporary, but you can save your filtered and edited reports ascustom reports.


##### Note

You can display your report data in a currency other than yourstore default. To display report data in another currency, click theselector and then select a currency.

The currency conversion rate used is based on the historical rate on the day of the transaction.


### Overview of Shopify Analytics filters

A filter is a statement that must be true for something to pass through it, and everything else is blocked or hidden.

For example, you can useBilling country is Australiaas a filter in a sales report. In this case, the report includes only the sales that were made to Australia. All the other sales are left out of the report.


```
Billing country is Australia
```

For another example, you can useBilling country is not Australia. If a sales report uses this filter, then the report displays all your sales worldwide, except for any sales in Australia. The Australian sales are left out of the report.


```
Billing country is not Australia
```

You can use theFiltersmenu in the configuration panel to filter your report. You can also apply filters by modifying the report'sShopifyQL query.


#### Components of a filter

A filter is always made up of three components in the following order:


> name>operator>values

name>operator>values


```
name
```


```
operator
```


```
values
```

- Thenameidentifies a specific filter, and corresponds with a column. For example:Billing city.
- Theoperatorcompares the values that you specify to the actual data. Depending on the filter that you select, there are a number of operators available to choose from. Theisoperator requires an exact match, behaving as an equals sign.
- Thevaluesare the specific words or numbers that you want to filter on. For example:Australia, orToronto or New York.


```
Billing city
```


```
is
```


```
Australia
```


```
Toronto or New York
```

For the example filterBilling country is Australia:


```
Billing country is Australia
```

- Billing countryis thename
- isis theoperator
- Australiais thevalue


```
Billing country
```


```
is
```


```
Australia
```

Here are a few more examples of filters:

- Sales channel is Point of Sale: A report that uses this filter includes only Point of Sale orders. Sales through other channels are left out.
- Product type is not Bracelet: A report that uses this filter includes the data for any product, except bracelets.


```
Sales channel is Point of Sale
```


```
Product type is not Bracelet
```


#### Using more than one filter

You can set up more than one filter for a report using theFiltersmenu in the configuration panel. By default, the report'sDate rangeis set up as a filter, but you can click or tap⊕to add additional filters to the report.

If a filter has onenamecomponent, but has more than onevalue, then use theone oftypes of operator, so that data is included in the report if any of the selected values match. For example:


```
one of
```

- Billing city is one of Toronto or New York City: In a report with this filter, data is displayed for both Toronto and New York City sales.
- Billing city is not one of Toronto or New York City: In a report with this filter, data is displayed for everything, except Toronto and New York City sales.


```
Billing city is one of Toronto or New York City
```


```
Billing city is not one of Toronto or New York City
```

If the filters use theisoperator and have differentnamecomponents, then data is included only if all the filters match. For example:


```
is
```

- Billing city is TorontoandSales channel is Online Store: In a report with these filters, data is included only for sales to Toronto that were made in the online store. Toronto POS sales aren't included. Neither are online store sales to New York.


```
Billing city is Toronto
```


```
Sales channel is Online Store
```


### Filter your reports

You can filter reports to narrow down the information that is included by default. For example, you can add a filter to display only sales for a specific sales channel, or to a specific shipping area.

Some reportscan't be filtered.


##### Steps:

- From your Shopify admin, go toAnalytics>Reports.
- Click the report that you want to add a filter to.
- In the configuration panel, click⊕in theFiltersmenu.
- From the menu, select a filter to add to the report. The filters are grouped by category.
- Customize your new filter:Click the defaultisoperator to select a new operator from the list.ClickAdd value, and then type any value that you want to filter by or select a value from the drop-down list. The drop-down menu displays values that are relevant to the report and time range, even if those values aren’t currently displayed in the report. If you want to filter by a value that is empty, then selectNoneto indicate that the value isn't applicable.ClickApply.
- Optional: If you want to set up more filters, then click⊕and set up more of them. If the filters use differentnameoperators, then data is included only if all the filters match.

From your Shopify admin, go toAnalytics>Reports.

Click the report that you want to add a filter to.

In the configuration panel, click⊕in theFiltersmenu.

From the menu, select a filter to add to the report. The filters are grouped by category.

Customize your new filter:


```
is
```


```
None
```

Optional: If you want to set up more filters, then click⊕and set up more of them. If the filters use differentnameoperators, then data is included only if all the filters match.

If you want to save the filtered report for future use, then clickSave as, enter a name, and clickSave. You can then open your custom report from theReportspage.


#### Remove filters

If you don't want to use a filter any more, then you can permanently remove it. You can't recover filters, so if you have set up a complex filter, then you might want to save the report with a new name.

To remove a filter, click the trashbin icon beside it in theFiltersmenu of the configuration panel.


#### Example: Filter the Sales over time report

TheTotal sales over timereport displays your sales across all your sales channels. You can limit your sales data to your Online Channel only, and display all sales except for the sales of a particular product.


##### Steps:

- From the Shopify admin, open theTotal sales over timereport.
- In the configuration panel, click⊕in theFiltersmenu.
- In theSelect filterdrop-down menu, selectSales channel. You don’t have to select theisoperator, because it’s the default.
- In theSelect valuefield, selectOnline Store.
- ClickApply.

The report now includes only sales through the Online Store channel.

You can also filter the data further to include sales in that channel for all but one specific product (for example,Dock Shoes):


```
Dock Shoes
```

- In the configuration panel, click⊕in theFiltersmenu.
- In theSelect filterdrop-down menu for the second filter, selectProduct title.
- Click theisoperator, and then selectis notto exclude a value.
- In theSelect valuefield, selectDock Shoes.
- ClickApply.


```
is
```


```
Dock Shoes
```

The report now has both filters. It includes only the sales through the Online Store channel, and excludes the Dock Shoes product.

If this is a one-time use report, then you could print or export it. If you wanted to keep the report for future use, then you could save it as acustom report.


### Add or remove columns in your reports

You can add and remove columns in the data table of most reports to include more or less information than is displayed by default. You can add or remove columns by adjusting whichmetricsanddimensionsare included in your report using the configuration panel.


##### Steps:

- From your Shopify admin, go toAnalytics>Reports.
- Click the report that you want to customize.
- Do any of the following actions:To add columns to the data table, use theMetricsorDimensionsmenus in the configuration panel and click⊕. Then, select the column that you want to add.To remove columns from the data table, click the trashbin icon next to theMetricorDimensionthat you want to remove.

From your Shopify admin, go toAnalytics>Reports.

Click the report that you want to customize.

Do any of the following actions:

If you want to save the edited report for future use, then clickSave as, enter a name, and clickSave. You can then open your custom report from theReportspage.


#### Example: Add a column to the Sessions by referrer report

If you're referencing theSessions by referrerreport and you want more specific details about your referrers, then you can addReferrer siteas a column in the report's data table.Referrer siteis adimension, so you can add it to the data table using theDimensionsmenu.


##### Steps:

- From the Shopify admin, open theSessions by referrerreport.
- In the configuration panel, click⊕in theDimensionsmenu.
- In theSelect dimensiondrop-down menu, selectReferrer site.
- ClickApply.

The report now displays the column that you added and the site referral data.


#### Relationships between metrics and dimensions in reports

As you customize your reports, certain options in theMetricsorDimensionsmenus become unavailable to add to your report. This is due to the relationship between the metrics and dimensions that you select, as Shopify Analytics intelligently limits the available options based on the metrics and dimensions already added to the report. This ensures that you can't create reports with incompatible data combinations.

For example, if your selected metric isAverage order value, then you can add dimensions such asMonthorProduct title, as that information is collected in the samesalesdataset. However, you can't addCredit card typeas a dimension, because that information is collected as part of thepaymentsdataset, and isn't related to average order value sales data. If you want to display your data grouped by theCredit card typedimension, then you need to select a relevant payments-related metric to display, such asGross paymentsorTransaction amount.


```
sales
```


```
payments
```

Incompatible metrics and dimensions are greyed-out in their respective configuration panel menus, with a message that the metric or dimension is "Not available given the existing selection". In theShopifyQL query editor, adding an incompatible metric or dimension to your query displays an error, with guidance on how to resolve the issue.


### Customizing the number of items in visualizations

Visualizationsdisplay a default number of items for the primary dimension in the report. For example, theTotal sales by productreport displays up to 5 products in the default simple horizontal bar graph visualization.

Using the configuration panel, you can display a custom number of items when selecting a supported visualization type. The following visualization types don't support customizing the number of items in the visualization:

- Display metric
- List by metric
- Histogram (frequency)
- RFM Grid
- Funnel

This customization option is also available only when using at least 1categoricaldimension in your report, which are dimensions not associated with time, such as products, channels, or regions. For example, you can change theTotal sales by productreport's default bar graph to display the top 10 products instead of the top 5. However, theTotal sales over timereport doesn't have this customization option by default, because the default primary dimension isDay, which is a time-based dimension. To add the option to customize the number of items in the visualization to that report, you'd need to add a categorical dimension, such asDiscount nameorProduct type, to the report.

To customize the number of items displayed in a visualization, in theVisualizationsmenu, click or tap theoption for the selected visualization type. Depending on the selected visualization type, you can adjust any of the following settings:

- Items shown: You can click the+or-icons to add or subtract the displayed number of items in the visualization by 1. You can also click the number in the center to set a specific number of items, and then clickApplyto refresh the visualization.
- Remaining items: You can select how you want all the remaining items not included in the visualized set to display. You can choose from any of the following options:Hide: Select to hide the rows of data not included in the visualization from thedata table. For example, if you choose to display only the top 3 products in a visualization, then you can hide all other products from the data table as well. TheSummaryand group total values still include data from the full dataset, but the excluded rows are omitted from the visualization and data table.Group: Select to group all items not included in your custom visualization set as a miscellaneous "Other" group, which applies to both the visualization and data table. This can be useful for focussing your visualization on your key contributors without completely excluding the data from the other items. For example, you can choose to display your top 3 products and group all other product sales as 1 extra "Other" item in your report. Grouping the remainder into "Other" applies only to the first 2 categorical dimensions. The report hides the remainder by default for any additional dimensions.List: Select to display all the remaining items as rows in the data table. For example, if you choose to display only the top 3 products in a visualization, then you can still include all other products in the data table as per usual.
- Ranking: When you select the option toGrouporHideremaining items, you can select the type of ranking system for the displayed dataset.This doesn't affect data sort order, and you must selectAscendingorDescendingsort order from the data table. You can choose ranking style from any of the following options:Top per group: Select to display the top number of items within each group. For example, when displaying the 3 top-selling products by week, this option displays the top 3 products per week, which can change from week to week, for all weeks included in the selected date range. So, Week 1 might display Product A, B, and C; Week 2 might display Product A, D, and E,; Week 3 might display Product D, C, and A, and so on.Top overall: Select to display the top overall items within the selected date range for each group. For example, when displaying the 3 top-selling products per week, this option displays the overall top 3 products for the selected date range of weeks, grouped by week. So, if over the selected date range, Products A, C, and D were the overall top-selling 3 items, then the report would display data for Product A and C for Week 1, data for Product A and D for Week 2, data for Product A and D for Week 3, and so on.


```
+
```


```
-
```

Some supported visualization types won't include certain customization settings because those customizations aren't supported by that type of visualization. For example, aDonutvisualization always groups the remainder of items as "Other", and so won't display theRemaining itemsoption to change it.

Additionally, theRemaining itemsandRankingsettings don't display when using aflat table. These settings also display only data for the first 2 categorical dimensions.

You can also use theShopifyQL query editor to customize theTOP Nvalueof the visualization and data table.


```
TOP N
```


### Uncustomizable reports

Not every report has the option to be filtered or edited. Uncustomizable reports won't display a filter or columns icon, indicating that the report must include specific data by default. However, you can stillset the time rangesfor all reports.

The following reports can't be filtered or edited:

- All default reports in theFinancecategory, except for theUnited States sales taxreport (can edit filters and columns).
- All default reports in theFraudcategory.
- All default reports in theOrderscategory, except for theShipping labelsreport (can edit filters and columns) andShipping labels over timereport (can edit filters).
- TheWeb Performancereport.


```
Finance
```


```
Fraud
```


```
Orders
```

### Selling subscriptions on Shopify POS

*Source: https://help.shopify.com/en/manual/sell-in-person/shopify-pos/payment-management/subscriptions*


## Selling subscriptions on Shopify POS

You can sell subscription products to your customers both online and in-store using theShopify Subscriptionsapp or acompatible third-party subscription appon the Shopify POS.

This allows in-store customers to purchase and manage subscription-based products with the same flexibility as buying online.


### Requirements for selling subscription products on Shopify POS

To sell subscriptions in-store using Shopify POS, you need to meet the following requirements:

- You need to install theShopify Subscriptions appor acompatible third-party subscription appon your store.
- You need toassign subscriptions to your productsand add a subscription cancellation policy in your Shopify admin.
- You need to have the Shopify POS app version 10.13 or higher.
- Your store must be usingShopify Payments.


### Considerations for selling subscriptions on Shopify POS

Before you offer subscription payments to your customers, review the following considerations:

- You can sell only your existing subscriptions in the Shopify POS. If you want to create or edit a subscription, then you need to manage this in your chosen subscription app in the Shopify admin.
- An order that contains a subscription can only be purchased by a supported credit card, debit card, or a digital wallet, such as Apple Pay, Google Pay, and Samsung Pay. If a customer wants to purchase other items in the order with a different payment method, then you need to create a separate order.
- The following card brands can be used for checking out subscription orders: Visa, Mastercard, AMEX, and Discover. Co-branded cards that run through these networks are also allowed.
- Gift cards can't be used as a payment method for subscriptions sold on the Shopify POS.
- The Shopify POS doesn't support split payment for subscriptions.
- You can't combine subscriptions with otherpurchase options.
- You can use theCustomer View appon an Android device to allow customers to review and consent to subscription and cancellation policies on your customer-facing display during checkout. The Customer View app must be on the 2.15 version or higher.
- Subscription products sold on the Shopify POS can only have a recurring shipping address within the sameshipping zone.
- You can't offership and carry outon orders that contain subscriptions on Shopify POS.

Learn more aboutconsiderations for subscription products.


### Shopify Subscriptions

When a customer wants to purchase a subscription in-store, you can process it on Shopify POS using theShopify Subscriptionsapp.


#### Add the Shopify Subscriptions tile to your POS device

To quickly access the Shopify Subscriptions app on your Shopify POS, you can add theShopify Subscriptionstile to each POS device that you sell subscription products with.


##### Note

You can manage the Shopify Subscriptions POS extension across all of your retail locations from your Shopify admin. To learn more, refer toActivate apps using POS UI Extensions.


##### Steps:

- In the Shopify POS app, tapAdd tileon the smart grid.
- TapApp, and then tapShopify Subscriptions.
- Next toShopify Subscriptions, tapAdd.
- TapSave.


#### Sell a subscription using Shopify Subscriptions

- From the Shopify POS, add a product to the cart. The line itemPurchase options availableappears under the product in the cart if purchase options, such as subscriptions, are available.
- To assign a subscription to the product, complete one of the following actions:Tap the product in the cart, and then tapSubscriptions.Tap theShopify Subscriptionstile on the smart grid.
- Select a subscription type, and then tapSave.
- In the Shopify POS cart,add a customer.
- To add a shipping address, in the POS cart, complete one of the following actions:If the customer has a shipping address saved, then select it from the list and tapSave.If no shipping address is saved, then tapAdd shipping addressand enter the address details.
- Enter a billing address in the available fields, or activateBilling same as shippingto use the same address. For digital products or services, only a billing address is required.
- TapCheckout.
- Select theCredit/debit cardpayment method for the order.
- Let the customer review the subscription and cancellation policy. If the customer wants to proceed with the order, tapConfirm.
- Process theCredit/debit cardpayment for the order.
- Optional: Select a receipt type for the proof of purchase. Whichever receipt option you select, the customer automatically receives a separate confirmation email that lets them view and manage their subscription. Learn more aboutsubscription management for customers.
- TapDone.

From the Shopify POS, add a product to the cart. The line itemPurchase options availableappears under the product in the cart if purchase options, such as subscriptions, are available.

To assign a subscription to the product, complete one of the following actions:

Select a subscription type, and then tapSave.

In the Shopify POS cart,add a customer.

To add a shipping address, in the POS cart, complete one of the following actions:

Enter a billing address in the available fields, or activateBilling same as shippingto use the same address. For digital products or services, only a billing address is required.

TapCheckout.

Select theCredit/debit cardpayment method for the order.

Let the customer review the subscription and cancellation policy. If the customer wants to proceed with the order, tapConfirm.

Process theCredit/debit cardpayment for the order.

Optional: Select a receipt type for the proof of purchase. Whichever receipt option you select, the customer automatically receives a separate confirmation email that lets them view and manage their subscription. Learn more aboutsubscription management for customers.

TapDone.
# Your account

*Source: https://help.shopify.com/en/manual/your-account*


*This section contains 17 subsection(s)*

## Managing billing

*Source: https://help.shopify.com/en/manual/organization-settings/billing*


*This section contains 4 subsection(s)*

### Billing preferences for Plus plan organizations

*Source: https://help.shopify.com/en/manual/organization-settings/billing/billing-preferences*


## Billing preferences for Plus plan organizations


##### Note

To access theBillingsection of your Shopify admin settings for your organization, you need to have a user role with organization-levelBillingpermission.

For organizations on the Plus plan, a single payment method is used to pay for all charges created by any store in your organization. When youadd a new storeto your organization, all charges related to that store are added to your organization bill. Individual charges, such as shipping label charges, are always billed to the main store's payment method and can't be charged to individual stores.

Learn more about availablepayment methodsfor your bills.


### Payment methods

A single payment method is used to pay for all charges created by any store in your organization. When youadd a new storeto your organization, all charges related to that store are added to your organization bill.


#### Add or replace a bank account

To update your bank account, you need thePay bills and edit preferences, including payment methodspermission.


##### Note

By entering your bank account information, you authorize Shopify or its agents to deposit and withdraw funds from your bank account by using the Automated Clearing House (ACH) network to verify your account and pay your bills.


##### Steps:

- From your Shopify admin, go toSettings.
- In theOrganizationsection, clickBilling.
- ClickBilling profile.
- In thePayment methodssection, do one of the following:To add a new bank account, clickAdd payment method.To replace a bank account, click the…button, and then clickReplace.
- Enter the bank account number and routing number of the bank account.
- Enter the store owner's name and select whether the account type isPrivateorBusiness.
- ClickStart verification.

From your Shopify admin, go toSettings.

In theOrganizationsection, clickBilling.

ClickBilling profile.

In thePayment methodssection, do one of the following:

Enter the bank account number and routing number of the bank account.

Enter the store owner's name and select whether the account type isPrivateorBusiness.

ClickStart verification.

In the next 1 to 3 business days, Shopify deposits two small amounts of less than $1 USD to your organization's bank account to verify your information. After these deposits have been made, you need to verify your organization's bank account.


#### Verify a bank account

- From your Shopify admin, go toSettings.
- In theOrganizationsection, clickBilling.
- ClickBilling profile.
- In thePayment methodssection, clickComplete verification.
- ClickComplete verification.

From your Shopify admin, go toSettings.

In theOrganizationsection, clickBilling.

ClickBilling profile.

In thePayment methodssection, clickComplete verification.

ClickComplete verification.

When verification is complete, the bank account is listed in thePayment methodssection.

A message is displayed if verification wasn't successful. Verify with your bank that your account information is correct before trying again.


### Address and currency

Your organization's address and currency are specified by your Shopify Plus contract. If you need to edit this information, then contact Shopify Plus Support.


### Taxes

If your organization address is locatedwithin a region where Shopify is required by law to charge taxeson your account charges, then the charges are displayed in your organization's bill. Additionally, if your organization address is located in a jurisdiction that allows or requires providing a tax ID number, then you can add your tax ID number inBilling>Billing profile.

### Billing preferences for stores in your organization

*Source: https://help.shopify.com/en/manual/organization-settings/billing/manage-store-billing*


## Billing preferences for stores in your organization


##### Note

To access theBillingsection of your Shopify admin settings for your organization, you need to have a user role with organization-levelBillingpermission.

If your organization isn't on the Shopify Plus plan, then each store in your organization is billed and invoiced separately. You can manage payment and review payment methods for your organization, and billing information for each store in your organization from theBillingsection of your Shopify admin.

Learn more about availablepayment methodsfor your bills.


### Manage payment methods

You canadd and manage backup payment methodsfor your organization andupdate your payment methodsat any time.

You can also add a payment method to a specific store in your organization by selecting the store from your store list, and then adding a payment method in theCurrent billing cyclesection.


### Manage Billing profiles

Each store's Billing profile displays the following information:

- Billing address
- Billing currency
- Store Tax ID is unique to each store in your organization.

If your organization address is locatedwithin a region where Shopify is required by law to charge taxeson your account charges, then the charges are displayed in your organization's bill. Additionally, if your organization address is located in a jurisdiction that allows or requires providing a tax ID number, then you can add your tax ID number inBilling>Billing profilein your Shopify admin settings.

You canupdate the billing addressand Tax ID for each store in your organization in the store's General settings.


##### Steps:

- From your Shopify admin, go toSettings>Billing.
- In theStore billingsection, select the store that you want to review.
- ClickBilling Profile.
- In theAddress and currencysection, do any of the following:

From your Shopify admin, go toSettings>Billing.

In theStore billingsection, select the store that you want to review.

ClickBilling Profile.

In theAddress and currencysection, do any of the following:

- clickManagetochange your billing address.
- In theTax IDsection, clickReplaceto change yourVAT.
- If you can use more than one currency in your location, then you can tap Manage to select a different billing currency.

- Save your changes.


### Manage subscriptions

In theSubscriptionssection of a store’s billing page, you can view active Shopify plan and app subscriptions for each store. You can select a subscription toupgrade or downgrade an app,uninstall an app, orupdate your plan.


##### Steps:

- From your Shopify admin, go toSettings>Billing.
- In theStore billingsection, select the store that you want to review.
- In theSubscriptionssection, you can view any active subscriptions, their cost, billing cycle, and next renewal date.
- Click a subscription to view and manage the subscription’s billing.

From your Shopify admin, go toSettings>Billing.

In theStore billingsection, select the store that you want to review.

In theSubscriptionssection, you can view any active subscriptions, their cost, billing cycle, and next renewal date.

Click a subscription to view and manage the subscription’s billing.

### Viewing bills and charges for your organization

*Source: https://help.shopify.com/en/manual/organization-settings/billing/view-bills*


## Viewing bills and charges for your organization


##### Note

To access theBillingsection of your Shopify admin settings for your organization, you need to have a user role with organization-levelBillingpermission.

You can view your current and past billing information for your organization from theBillingsection of your Shopify admin settings.

For more information your bill, refer toTypes of charges on your Shopify bill.


### Current billing cycle information

TheCurrent billing cyclesection of theBillingpage contains the following information:

- Bank account: the bank and last four digits of your account.
- Credit card: the card type and last four digits of the card.
- PayPal: indicates that PayPal is used for payments and the PayPal email address.
- UPI (India only): indicates that UPI is used for payments and the UPI username.
- Manual payments: indicates that payments are made manually.


### Current billing cycle detailed information

The detailed view of a bill contains the following types of charges.


### View bills

You can review your current billing cycle or past bills in your Shopify admin. You can also review archived bills. Bills are archived if either of the following are true:

- A store had bills before it joined your organization.
- A store had bills before your organization's billing was transferred to an organization.


##### Steps:

- From your Shopify admin, go toSettings>Billing.
- Do any of the following to review your bills:

From your Shopify admin, go toSettings>Billing.

Do any of the following to review your bills:

- In theCurrent billing cyclesection, clickView current chargesto review detailed information about all charges on your current bill.
- Review any past bills in the bill index.
- Click on any past bills to review past charges.
- ClickView archive.

- From your Shopify admin, go toSettings>Billing.
- In theStore billingsection, select the store that you want to review.
- Do any of the following to review your bills:

From your Shopify admin, go toSettings>Billing.

In theStore billingsection, select the store that you want to review.

Do any of the following to review your bills:

- In theCurrent billing cyclesection, review your current billing period and total sum of charges accrued during the current billing cycle. ClickView detailsto review detailed information about all charges on your current bill.
- In thePast billssection, you can view paid, open, failed, and processing bills. Learn more aboutbill statuses.
- To review archived bills, clickView archive.
- ClickSubscriptionsto review any subscription charges for that store.


#### Export bill history

You can export bills for your organization as a comma-separated value (CSV) file.


##### Steps:

- From your Shopify admin, go toSettings>Billing.
- Do one of the following:To export the current page of bills or bills within a date range, do the following:ClickExport bills.Select the grouping of bills that you want to export.ClickExport bills.To export specific bills, do the following:Select the bills that you want to export.ClickExport selected bills.

From your Shopify admin, go toSettings>Billing.

Do one of the following:

- From your Shopify admin, go toSettings>Billing.
- In theStore billingsection, select the store that you want to review.
- Do one of the following:To export the current page of bills or bills within a date range, do the following:ClickExport bills.Select the grouping of bills that you want to export.ClickExport bills.To export specific bills, do the following:Select the bills that you want to export.ClickExport selected bills.

From your Shopify admin, go toSettings>Billing.

In theStore billingsection, select the store that you want to review.

Do one of the following:


### Create an expense report

You can create an expense report for your organization from your past charges based on their respective charge dates. This report includes details such as stores, charge categories and date range. The expense report CSV file is sent to the email address associated with your Shopify account.

Your expense report provides the following details about your organization:

- Bill date: This is the date when the charge was added to a bill, taxes were calculated, and payment was processed. For instance, if you bought a shipping label on November 14, but it was included in a billing cycle ending on November 28, then the bill date is November 28.
- Charge category: Examples include App, Subscription, Shipping, and Transaction Fees.
- Charge date: This is the date when the charge was initiated. For example, if you purchased a shipping label on November 14, then the charge date is November 14.
- Store name: Displays the names of either all selected stores or specific ones that you chose to incorporate in the details of your expense report.


##### Steps:

- From your Shopify admin, go toSettings>Billing.
- In thePast billssection, click…and then clickCreate expense report.
- In theExpense Reportpage, customize your report by selecting specific stores, charge categories, and dates.

From your Shopify admin, go toSettings>Billing.

In thePast billssection, click…and then clickCreate expense report.

In theExpense Reportpage, customize your report by selecting specific stores, charge categories, and dates.

- In theReport detailssection, use theStoresmenu to search for or select specific stores.
- In theReport detailssection, use theCharge categoriesmenu to search for or select charge categories.
- In theDate rangesection, use theDurationmenu to create an expense report from the past 7, 30, 90, or 365 days. You can also select a custom start and end date.

- After you've configured your report, clickExport report.

- From your Shopify admin, go toSettings>Billing.
- In theStore billingsection, select the store that you want to review.
- In thePast billssection, click…, and then clickCreate expense report.
- In theExpense Reportpage, customize your report by selecting specific stores, charge categories, and dates.

From your Shopify admin, go toSettings>Billing.

In theStore billingsection, select the store that you want to review.

In thePast billssection, click…, and then clickCreate expense report.

In theExpense Reportpage, customize your report by selecting specific stores, charge categories, and dates.

- In theReport detailssection, use theStoresmenu to search for or select specific stores.
- In theReport detailssection, use theCharge categoriesmenu to search for or select charge categories.
- In theDate rangesection, use theDurationmenu to create an expense report from the past 7, 30, 90, or 365 days. You can also select a custom start and end date.

- After you've configured your report, clickExport report.

### Organization permissions

*Source: https://help.shopify.com/en/manual/your-account/users/roles/permissions/organization-permissions*


## Organization permissions


##### Plan requirement

Custom organization-level roles are available only for organizations on the Shopify Plus plan.

Organization permissions grant access to different areas of the Shopify admin to manage organization-level tasks, including changes to stores where those users don't have store permissions.

You can assign organization permissions to roles with theOrganization rolecategory. Learn more aboutrole categories.


### Description of organization role permissions

You can assign the following organization permissions to a role in theOrganization rolecategory.


#### Stores

TheStoresorganization permission allows users to manage the stores in your organization. A user role with this permission cancreate new storesand approve any additional plan fees that might be needed for the store.

For example, if you create a store that isn’t covered by your contract, then a user with an organization role with theStoresorganization permission can approve the fee for the new store.

This permission doesn't allow users to approve the following fees:

- Contract fees
- App fees


#### Business entities

TheBusiness entitiesorganization permission allows users to access business entities for your organization. This permission contains the following granular permissions:


#### Billing


##### Note

TheBillingorganization permissions aren't the same as theFinancestore permissions.Billingorganization permissions grant access to billing for the entire organization, not just specific stores.

TheBillingorganization permission allows users to view bills and billing preferences for the organization, including payment methods.


#### Analytics overview

TheAnalytics overvieworganization permission allows users to view sales and order data. A user with this permission can perform the following tasks:

- View sales and order data for all stores in the organization.
- View sales and order data for specific stores.
- Access detailed reports from within a store's Shopify admin.

Users with this permission can view aggregate data for all stores across an organization in the Shopify admin. To view detailed reports in a store's Shopify admin, the user role must have theReportsstore permissionfor that store.

Users with this permission can also access analytics and report data for multiple stores. Learn more aboutmulti-store reporting for your organization.


#### Feature test drives

TheFeature test drivesorganization permission allows users to access and manage feature test drives. Learn more aboutfeature test drives.

## Managing business entities

*Source: https://help.shopify.com/en/manual/your-account/business-entities*


## Managing business entities


##### Early access

Business entity management is in early access and is available only for certain organizations on the Plus and enterprise commerce plans.

As your business grows, your business structure might change. When your business changes, you need to update the business details required for your type of business. For example, if you expand your business intointernational markets, then you need toprovide information for Shopify Paymentsfor the markets that you're expanding into.

You can update your business information and add new business entities from theSettings>Organizationpage of your Shopify admin in theBusiness entitiessection.


### Considerations

Review the following considerations for managing business entities from your Shopify admin:

- Business entity management is available only for organizations on the Plus and enterprise commerce plans.
- You can sell products from multiple business entities on a single store. Learn more aboutmanaging international markets.
- The information required for your entity depends on the country where your store is operating from. Refer to the list of requirements for eachsupported countryfor Shopify Payments.
- Each time that a user reveals sensitive information related to your business entity, the action is logged in theUser management activity logon theUsers>Securitypage of your Shopify admin settings. Learn more about theUser management activity log.
- When selling with business entities, you need toadd a new marketfor each entity.


### User permission requirements

The following users can view and manage business entities:

- Theorganization owner
- Users with theOrganization administratororganization role
- Users withBusiness entitiesorganization permissions

If your store usesShopify Payments, then you need to deactivate Shopify Payments before you can change your store's country in your Shopify admin. Only thestore ownercan deactivate Shopify Payments.


### Manage business entities

Eligible users can view and manage your organization's business entities from theSettings>Organizationpage of your Shopify admin.

Your business entity must include the following information:

- The country your business is operating from
- The type of business that you're operating
- The details of your business, such as registered business name and address
- Any individuals who ultimately own or control the business
- Supporting documentation, including government identification, for the business and individuals associated with the business

The information that you add to your business entity in your Shopify admin must match your legal documentation and identification exactly. For example, if your supporting documentation lists your business name as "Example123 Limited", then enterExample123 Limitedin the form.


##### Tip

You cansearchthrough your list of business entities, as well assortthem by name or country. Learn more aboutsearching and filtering your lists in the Shopify admin.


#### Add a business entity

You can add a new business entity from theSettings>Organizationpage of your Shopify admin. You need to include the country that your business is operating from, and how the business is registered.

The information that you need to add to your business entity depends on the following factors:

- The country that your business is operating from
- Whether you're selling as an individual or have a registered business
- If your business is registered, then the type of business that you're operating

After you create a business entity, you can edit the business entity to add additional details, such as persons and required documentation for your business type.


##### Steps:

- From your Shopify admin, go toSettings>Organization.
- In theBusiness entitiessection, clickAdd.
- In theBusiness detailssection, select the country that your business is operating from from the drop-down menu.
- Select theIndividualbusiness registration type.
- In thePersonsection, fill out your name and address.
- ClickSave.
- Optional: You canedit your business entityto add additional business details, such as a nickname, or personal details, such as uploading government identification.

From your Shopify admin, go toSettings>Organization.

In theBusiness entitiessection, clickAdd.

In theBusiness detailssection, select the country that your business is operating from from the drop-down menu.

Select theIndividualbusiness registration type.

In thePersonsection, fill out your name and address.

ClickSave.

Optional: You canedit your business entityto add additional business details, such as a nickname, or personal details, such as uploading government identification.

- From your Shopify admin, go toSettings>Organization.
- In theBusiness entitiessection, clickAdd.
- In theBusiness detailssection, select the country that your business is operating from from the drop-down menu.
- Select theRegisteredbusiness registration type.
- Select the type of business that you're operating from the drop-down menu.
- In theRegistered business namefield, enter your registered business name. This name must match the business name on any legal documentation for your business.
- Optional: In theNicknamefield, enter a nickname for your business. The nickname displays in your Shopify admin and is for your personal reference only.
- In theBusiness entity addresssection, enter the business address. The address must be in the same country that your business is operating from.
- ClickSave.
- From the business details page, add any required people, government identifiers, and documents.

From your Shopify admin, go toSettings>Organization.

In theBusiness entitiessection, clickAdd.

In theBusiness detailssection, select the country that your business is operating from from the drop-down menu.

Select theRegisteredbusiness registration type.

Select the type of business that you're operating from the drop-down menu.

In theRegistered business namefield, enter your registered business name. This name must match the business name on any legal documentation for your business.

Optional: In theNicknamefield, enter a nickname for your business. The nickname displays in your Shopify admin and is for your personal reference only.

In theBusiness entity addresssection, enter the business address. The address must be in the same country that your business is operating from.

ClickSave.

From the business details page, add any required people, government identifiers, and documents.


#### Edit a business entity

You can edit any of the following details of an existing business entity from the details page:

- Business details such as address or nickname
- People associated with your business
- Government identifiers
- Supporting documentation

You can't edit the type of business, or the country that the business is operating from. If your business has changed, for example from a sole proprietorship to a private corporation,add a new businessinstead, and thenset the new business entityon any stores that you want to update.


##### Steps:

- From your Shopify admin, go toSettings>Organization.
- In theBusiness entitiessection, click the name of the business that you want to edit.
- Update any of the following details:

From your Shopify admin, go toSettings>Organization.

In theBusiness entitiessection, click the name of the business that you want to edit.

Update any of the following details:

- In theBusiness detailssection, click theicon, and then edit any details that you want to update.
- In thePersonal detailssection, click theicon, and then update your personal information, or add supporting documentation in theGovernment identifiersandDocumentssections.

- ClickSave.

- From your Shopify admin, go toSettings>Organization.
- In theBusiness entitiessection, click the name of the business that you want to edit.
- Update any of the following details:

From your Shopify admin, go toSettings>Organization.

In theBusiness entitiessection, click the name of the business that you want to edit.

Update any of the following details:

- In theBusiness detailssection, click theicon, and then edit any details that you want to update.
- In thePeoplesection,manage people.
- In theGovernment identifiersandDocumentssections, add supporting documentation.

- ClickSave.


#### Archive a business entity

You can archive a business entity from yourOrganizationsettings. Archived entities are read-only, and can't be used for stores,markets, payments, or other Shopify services such asShopify BalanceorShopify Capital. You can't archive a business entity that's currently in use by stores, or when there's a pending payout.

You can unarchive a business entity from theArchivedview in your business entities list at any time.


##### Steps:

- From your Shopify admin, go toSettings>Organization.
- In theBusiness entitiessection, click the name of the business that you want to archive.
- ClickArchive.
- In theArchive business entitydialog, clickArchive.

From your Shopify admin, go toSettings>Organization.

In theBusiness entitiessection, click the name of the business that you want to archive.

ClickArchive.

In theArchive business entitydialog, clickArchive.

- From your Shopify admin, go toSettings>Organization.
- In theBusiness entitiessection, click the name of the business that you want to archive.
- ClickArchive.
- In theArchive business entitydialog, clickArchive.

From your Shopify admin, go toSettings>Organization.

In theBusiness entitiessection, click the name of the business that you want to archive.

ClickArchive.

In theArchive business entitydialog, clickArchive.

To unarchive an archived business entity, click the name of the business that you want to unarchive, and then clickActions>Unarchive.


#### Set a store's default business entity


##### Plan requirement

If your store or organization is on the Shopify Plus plan, and you have multiple payment entities, then you need to contact Shopify Plus Support to change a store's default business entity.

You can set a default business entity for a store from theSettings>Generalpage of your Shopify admin. Before you can set a new default business entity for your store, you need to deactivate Shopify Payments. If you change to a different business entity, then you need to add the entity to your organization settings first.

If your store usesShopify Payments, then you need to deactivate Shopify Payments before you can change your store's country in your Shopify admin. Only thestore ownercan deactivate Shopify Payments.


##### Steps:

- From your Shopify admin, go toSettings>General.
- In theStore detailssection, click theicon next toBilling address.
- Clickdeactivate Shopify Payments.
- In the dialog, clickDeactivate Shopify Payments.
- In theBusiness entitysection, click theicon.
- In theSwitch store business entitydialog, select a business entity from the drop-down menu.
- ClickConfirm.
- Go to thePaymentspage.
- ClickActivate Shopify Payments.

From your Shopify admin, go toSettings>General.

In theStore detailssection, click theicon next toBilling address.

Clickdeactivate Shopify Payments.

In the dialog, clickDeactivate Shopify Payments.

In theBusiness entitysection, click theicon.

In theSwitch store business entitydialog, select a business entity from the drop-down menu.

ClickConfirm.

Go to thePaymentspage.

ClickActivate Shopify Payments.


### Manage people

If your business isn't an individual business, then add any individuals who ultimately own or control the business, including the following types of people:

- The business owner
- Account representatives, such as a senior executive with legal signing authority
- Equity owners
- Directors of the business

You can view and manage people associated with your business in thePeoplesection of the business details page.

If your business type isIndividual business, then thePeoplesection doesn't display in your Shopify admin. You can manage your personal information from theBusiness detailssection of the details page.


#### Relationship to business details

When you add a person to a business entity, you need to add their personal information, such as name and date of birth, contact information, and residential address. You also need to define the person's relationship to the business. You can select one or more of the following roles for each person:

- Account representativeYou can only add one account representative to an entity.
- Executive
- Director
- Equity ownerIf you selectEquity owner, then enter theEquity percentage. The total equity percentage for all people in the entity can't exceed a total of 100 percent.


#### Add a person to a business entity

You can add a new person to your business entity, or you can select an existing person from another business entity in your organization.


##### Steps:

- From your Shopify admin, go toSettings>Organization.
- In theBusiness entitiessection, click the name of the business that you want to edit.
- In thePeoplesection, clickAdd.
- Select a person from the drop-down menu or search for a person.
- ClickSave.

From your Shopify admin, go toSettings>Organization.

In theBusiness entitiessection, click the name of the business that you want to edit.

In thePeoplesection, clickAdd.

Select a person from the drop-down menu or search for a person.

ClickSave.

- From your Shopify admin, go toSettings>Organization.
- In theBusiness entitiessection, click the name of the business that you want to edit.
- In thePeoplesection, clickAdd.
- ClickAdd new person
- Fill out the details for the person.
- ClickSave.
- From the person's details page, add any required government identifiers and documents.

From your Shopify admin, go toSettings>Organization.

In theBusiness entitiessection, click the name of the business that you want to edit.

In thePeoplesection, clickAdd.

ClickAdd new person

Fill out the details for the person.

ClickSave.

From the person's details page, add any required government identifiers and documents.


#### Edit a person's details

You can manage a person's contact information, relationship to your company, and update supporting documentation from the person's details page.

If your business type isIndividual, then thePeoplesection doesn't display in your Shopify admin. You can manage your personal information from thebusiness entity details pageinstead.


##### Steps:

- From your Shopify admin, go toSettings>Organization.
- In theBusiness entitiessection, click the name of the business that you want to edit.
- In thePeoplesection, click the name of the person that you want to edit.
- Edit any details that you want to change.
- ClickSave.

From your Shopify admin, go toSettings>Organization.

In theBusiness entitiessection, click the name of the business that you want to edit.

In thePeoplesection, click the name of the person that you want to edit.

Edit any details that you want to change.

ClickSave.


#### Remove a person

If a person no longer has control of your business, then you can remove them from the business entity.


##### Steps:

- From your Shopify admin, go toSettings>Organization.
- In theBusiness entitiessection, click the name of the business that you want to edit.
- In thePeoplesection, click the name of the person that you want to remove.
- ClickActions>Remove.
- In the dialog, clickDeleteto confirm.

From your Shopify admin, go toSettings>Organization.

In theBusiness entitiessection, click the name of the business that you want to edit.

In thePeoplesection, click the name of the person that you want to remove.

ClickActions>Remove.

In the dialog, clickDeleteto confirm.


### Manage government identifications

Government identification might be required for both your business and for people in your business.

The identification needed, and accepted types of identification depends on the country where your store is based and your business type. Learn more aboutgeneral requirementsandcountry-specific information requirements for Shopify payments.

After you select a country and government identifier type, the identification number field in your Shopify admin displays the number that you need to enter.


#### Add government identification

After you enter the identification number, the number is hidden by default. Onlyeligible userscan view the number.


##### Steps:

- From your Shopify admin, go toSettings>Organization.
- In theBusiness entitiessection, click the name of the business that you want to manage.
- Optional: If the government identification is for a person, then click the name of the person.
- In theGovernment identificationssection, clickAdd government identification.
- Verify your identity.
- In theAdd government identificationdialog, add the following information:
- Select a country or region.
- Select an identification type.
- Enter the identification number that matches the required number of digits displayed.
- ClickAdd identifier.

From your Shopify admin, go toSettings>Organization.

In theBusiness entitiessection, click the name of the business that you want to manage.

Optional: If the government identification is for a person, then click the name of the person.

In theGovernment identificationssection, clickAdd government identification.

Verify your identity.

In theAdd government identificationdialog, add the following information:

Select a country or region.

Select an identification type.

Enter the identification number that matches the required number of digits displayed.

ClickAdd identifier.


#### Edit government identification

You can update existing government identification for your business entity or for people in the entity, such as an identification number.


##### Steps:

- From your Shopify admin, go toSettings>Organization.
- In theBusiness entitiessection, click the name of the business that you want to manage.
- Optional: If the government identification is for a person, then click the name of the person.
- In theGovernment identificationssection, click>.
- In the dialog, edit or update the details.
- ClickSave identifier.

From your Shopify admin, go toSettings>Organization.

In theBusiness entitiessection, click the name of the business that you want to manage.

Optional: If the government identification is for a person, then click the name of the person.

In theGovernment identificationssection, click>.

In the dialog, edit or update the details.

ClickSave identifier.


#### Delete government identification

You can delete government identification that's no longer required for your business entity or person.


##### Steps:

- From your Shopify admin, go toSettings>Organization.
- In theBusiness entitiessection, click the name of the business that you want to manage.
- Optional: If the government identification is for a person, then click the name of the person.
- In theGovernment identificationssection, click>Delete.
- In the dialog, clickDelete.

From your Shopify admin, go toSettings>Organization.

In theBusiness entitiessection, click the name of the business that you want to manage.

Optional: If the government identification is for a person, then click the name of the person.

In theGovernment identificationssection, click>Delete.

In the dialog, clickDelete.


### Manage documents

Documentation is required for both your business and for people in your business. The documentation needed, and accepted documentation depends on the country where your business is operating from and your business type. Learn more aboutgeneralandcountry-specificinformation requirements for Shopify payments.

After you upload a document, you can't edit it. If you need to replace a document, then you need to delete the document, and then add a new document of the same type to replace it.


#### Add a document

Some types of documentation, such as a driver's license, have both a front and back side. After you select the type of document, you'll be prompted to upload either one document, or both a front and back document.

To view documents that you've uploaded, go to theDocumentssection on the details page of the entity or person. To review the document file, click the file link.


##### Steps:

- From your Shopify admin, go toSettings>Organization.
- In theBusiness entitiessection, click the name of the business that you want to manage.
- Optional: If the government identification is for a person, then click the name of the person.
- In theDocumentssection, clickAdd document.
- In theAdd documentdialog, select the type of document that you want to add from the drop-down menu.
- ClickAdd file, and then select a document from your device.
- Optional: Edit the name of the document.
- ClickDone.

From your Shopify admin, go toSettings>Organization.

In theBusiness entitiessection, click the name of the business that you want to manage.

Optional: If the government identification is for a person, then click the name of the person.

In theDocumentssection, clickAdd document.

In theAdd documentdialog, select the type of document that you want to add from the drop-down menu.

ClickAdd file, and then select a document from your device.

Optional: Edit the name of the document.

ClickDone.


#### Delete a document

You can delete a document that's no longer required for your business entity or person, or that you've replaced with updated documentation.


##### Steps:

- From your Shopify admin, go toSettings>Organization.
- In theBusiness entitiessection, click the name of the business that you want to manage.
- Optional: If the government identification is for a person, then click the name of the person.
- In theDocumentssection, click>Delete.
- In the dialog, clickDelete.

From your Shopify admin, go toSettings>Organization.

In theBusiness entitiessection, click the name of the business that you want to manage.

Optional: If the government identification is for a person, then click the name of the person.

In theDocumentssection, click>Delete.

In the dialog, clickDelete.


### View government identification and documentation details


##### Caution

Government identifiers and documentation are sensitive information. Only assign permissions to view this information to your most trusted users.

The identification number is hidden by default.Eligible userscan reveal the identification number temporarily.

After you navigate away from the page, close your browser tab, or close theShopify app, the identification number reverts to hidden.

Each time that a user reveals sensitive information related to your business entity, the action is logged in theUser management activity logon theUsers>Securitypage of your Shopify admin settings. Learn more about theUser management activity log.


##### Steps:

- From your Shopify admin, go toSettings>Organization.
- In theBusiness entitiessection, click the name of the business that you want to manage.
- Optional: If the government identification is for a person, then click the name of the person.
- View information for either of the following details:

From your Shopify admin, go toSettings>Organization.

In theBusiness entitiessection, click the name of the business that you want to manage.

Optional: If the government identification is for a person, then click the name of the person.

View information for either of the following details:

- In theGovernment identificationssection, review the region and name. Clickto reveal the identification number.
- In theDocumentssection, click the file link next to the document that you want to view.

- Follow the suggested verification method to verify your account.

## How to Contact Shopify Support

*Source: https://help.shopify.com/en/manual/your-account/contact-shopify-support*


## How to Contact Shopify Support

Shopify provides various support options to help you resolve issues with your store. This article outlines the different ways to get assistance based on your needs and plan type.


### Support for the Shop app

Support for the Shop app is divided between customers who use the app to shop, and merchants who use the Shop app as a sales channel.

- Customer-facing support: The Shop app support team helps customers using the app for shopping, order tracking, and payment options. Shop app users can visit theShop Help Centerto learn how to contact a store or shipping carrier, or report an issue using the Shop app.
- Merchant-facing support: If you're a merchant with questions about theShop channel, then you must contact Shopify Support directly. Merchant-specific issues aren't handled by Shop app support.


### Getting help with apps

Most apps in theShopify App Storeare built by third-party developers, and support varies depending on who created the app.

Shopify only provides support forApps by Shopify. For apps or sales channels built by third-party developers, you need to contact the developer directly.

For detailed information about getting support for apps, visitGetting support for your apps.


### Getting help with code questions

Shopify.devis the best place to find code solutions. You can also ask the .dev assistant. Click the search bar, and then clickOpen Assistantand ask your questions about code.Shopify Communityis also a great place to ask questions and get help from developers on the forums. Unless you're on the Shopify Plus plan or a Shopify Partner, Shopify Support can't help with most custom code issues.


### Support for free themes from Shopify

Shopify provides support forfree themes developed by Shopify, including basic troubleshooting, admin management, and guidance on certain business topics such as marketing. Coding modifications are outside Shopify Support’s scope.

If you use a free Shopify theme and are on theBasic plan or higher, then you get up to 60 minutes of free design support (in 15-minute increments) for small theme changes.


### Support for paid third-party themes

For paid third-party themes, support is provided by the theme developer, not Shopify Support. You canaccess theme documentation and contact developer support through your Shopify admin.

Third-party developers typically don’t offer customizations. For help customizing a paid theme, you canhire a Shopify Partner. Review the full details abouttheme support, eligibility, and the Shopify Design Policy.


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

Visit theShopify Help Centerand use the AI Search bar to ask your question. Available 24/7, AI Search can help in the following ways:

- Direct you to relevant help articles
- Provide easy-to-follow, step-by-step instructions

Step 2: Ask specific questions

Ask detailed questions to AI Search about your issue. Often, the suggested resources and articles will contain everything you need to resolve your problem without waiting for a Support Advisor.


#### Connect with a human support advisor

If AI Search doesn’t resolve your issue, then you can connect with a Shopify Support advisor.


##### Steps:

- Go tohelp.shopify.com.
- Click theChat with usbutton located at the bottom-right corner of the page to connect with a Shopify Support advisor.
- Log in if prompted.ClickLog into access your account.If you can’t log in or are new to Shopify, then clickI can't access my accountorNew to Shopify? Get Started.Alternatively, if you can't log in, then you can complete theCan't log inform athttps://help.shopify.com/en/contact/login-issue
- Complete the login process using your email and password or alternative methods such as passkeys, Facebook, or Google. You might need to enter a verification code sent to your phone.
- Select your active store.
- After logging in, the Help Center chat will open, placing you in the support queue with the estimated wait time displayed.


##### Note

You must be logged into your store to connect with a Shopify Support advisor. If you submitted theCan't log in form, then aSupport Inboxticket won't be created on your behalf. Support Inbox tickets are generated only after live chat sessions with advisors.


#### Maximizing your Shopify Support experience

These tips help you get faster, more effective assistance from Shopify Support:

- Share screenshots: Help support advisors understand your issue quickly by sharing relevant screenshots. Click thePaperclipicon in the chat to attach files
- Be specific: Describe your issue in detail, including what you were trying to do and what happened instead
- Have your store information ready: Make sure you know which store you need help with


#### Shopify Support limitations and availability

Understanding the following limitations helps set proper expectations for your support experience:

- No phone support for non-Plus plans or non-Retail: Unfortunately, you can't request a callback or phone Shopify directly if you're on a Basic, Grow, or Advanced plan
- No email support for non-Plus plans or non-Retail: For stores on non-Shopify Plus plans or non-Retail, AI Search is the default support experience and only way to connect with a Support Advisor
- 24/7 availability: AI Search is available around the clock, every day of the year
- Leave the queue: If you no longer need support while waiting, then you can clickLeave queueto exit


#### Enhanced Shopify Plus Support options

If your store is on the Shopify Plus plan, then you have the following additional support options that you can access through the Help Center:

- Chat with Plus Support: Chat with Plus Support Advisors through the Help Center chat
- Phone support: Direct phone line to Plus Support Advisors
- Email support: Submit tickets by email, with typical response times of 48 hours


#### Enhanced Retail Support options

If your store is on Retail, then you have the following additional support options that you can access through the Help Center:

- Phone support: Direct phone line to Retail Support Advisors
- Email support: Submit tickets by email, with typical response times of 48 hours

## Choosing your account language and region

*Source: https://help.shopify.com/en/manual/your-account/languages*


## Choosing your account language and region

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

You can select an alternative language for your Shopify admin in your account settings. Vietnamese content created for your store or customer-facing surfaces remains unchanged.


### Change your account language

Changing your account language changes only the language that is displayed to you in your Shopify admin. It won't affect the language of your online storefront. To change the language of your online storefront, refer toTranslating themes.


##### Note

The language that is used in your Shopify app is determined by your device's language settings. Learn more aboutchanging the Shopify app language.


##### Steps:

- From your Shopify admin, click your store name in the top bar.
- Click your profile.
- In thePreferred languagesection, click theLanguagedrop-down menu, and then select a language from the list.
- ClickSave.

From your Shopify admin, click your store name in the top bar.

Click your profile.

In thePreferred languagesection, click theLanguagedrop-down menu, and then select a language from the list.

ClickSave.


### Change your account region

Changing your account region adjusts the numbers, currencies, time, and date in your Shopify admin to match the standard formatting of the region that you choose.


##### Steps:

- From your Shopify admin, click your store name in the top bar.
- Click your profile.
- In thePreferred languagesection, clickChange regional format.
- In theRegional formatdialog, click theRegiondrop-down menu, and then select a region from the list.
- ClickDone.
- ClickSave.

From your Shopify admin, click your store name in the top bar.

Click your profile.

In thePreferred languagesection, clickChange regional format.

In theRegional formatdialog, click theRegiondrop-down menu, and then select a region from the list.

ClickDone.

ClickSave.

Review the following examples using $ USD for the numbers, currencies, time, and date formats of each language and region. You might have shortened versions of these formats in your Shopify admin, depending on the information that's being displayed.


### Reporting admin language issues

If you notice any language issues in the Shopify admin, then you can report them by using a dedicated language feedback form.


#### Activate the language feedback form

To submit language feedback, you need to activate the feedback form in your Shopify account settings.

After you activate the feedback form, you can click theXicon to close the feedback form until your next session. You can also deactivate the feedback form from your Shopify account.


##### Steps:

- From your Shopify admin, click your store name in the top bar.
- Click your profile.
- In thePreferred languagesection, selectGive language feedback.
- ClickSave.

From your Shopify admin, click your store name in the top bar.

Click your profile.

In thePreferred languagesection, selectGive language feedback.

ClickSave.


#### Submit language feedback

If you activated theReport a language issuefeedback form in your account settings, then the feedback form displays in your Shopify admin.

You can report language issues by clicking the form, and then submitting feedback in either of the following two ways:

- Click specific text in your admin to add it to the feedback form.
- Submit general feedback.

You can provide additional feedback details by entering a description of the feedback, and selecting the type of problem from the available types. You can choose from the following issue types:

- Unclear or confusing
- Formatting
- Error


##### Steps:

- In your Shopify admin, clickReport a language issue.
- Click the text that you want to submit feedback for.
- Optional: In theType of problemfield, select the issue type.
- Optional: In theDescribe the problemfield, enter a description of the problem with the selected text.
- ClickSubmit.

- In your Shopify admin, clickReport a language issue.
- ClickGive general feedback.
- Provide either or both of the following feedback details:

- In theType of problemfield, select the issue type.
- In theDescribe the problemfield, enter a description of the problem.

- ClickSubmit.

## Logging in to your Shopify account

*Source: https://help.shopify.com/en/manual/your-account/logging-in*


*This section contains 10 subsection(s)*

### Adding a domain to Shopify

*Source: https://help.shopify.com/en/manual/domains/add-a-domain*


*This section contains 8 subsection(s)*

### Identity verification on Shopify

*Source: https://help.shopify.com/en/manual/your-account/logging-in/identity-verification*


## Identity verification on Shopify

Identity verification protects your business from impersonation, account takeovers, and fraudulent activities. This process helps Shopify comply with financial regulations and keeps your business and customers safe.


### Identity verification requirements

Identity verification helps confirm the correct person or business is involved. This includes information about who completes verification, what documents are needed, and how data is protected.


#### Who needs to complete the identity verification request

In most cases,the store owneris required to complete the identity verification request. A reverification might be requested when account details change or during periodic reviews.

An identity verification request might be sent to a specific individual outside of the store's administrators. This occurs when submitting certain forms, such asreporting a merchant, or when an individual has requested an update to the details on their account.


#### Items needed for identity verification request

To complete the identity verification process, the following items are required:

- A valid, government‑issued photo ID such as a passport, driver’s license, or national identification card.
- A selfie or short liveness check using your device’s camera.
- A device with a working camera, good lighting, and a stable internet connection.


### Complete identity verification request

Identity verification takes a few minutes but can take longer when manual review of the information is required. Any requests for additional information are communicated through the Shopify admin or by email. Certain Shopify account features might be restricted until verification is complete.


##### Steps:

- From your Shopify admin, click the identity verification prompt to start the verification process. Alternatively, click the secure link in the verification email.
- Review the information in the “Verify your identity” window, then clickAgree and continue.
- Continue with the verification process on your mobile device or chooseOther optionsto use another device.
- Photograph your original physical ID document. Scans, photocopies, or screen images aren't accepted. Ensure all four corners are displayed and no fingers cover any information.
- If your document has two sides, then photograph both the front and back.
- Complete the selfie or liveness check by following the on-screen instructions. Keep your face well-lit and remove hats, masks, or tinted glasses.
- After all photos are captured, the verification is automatically submitted and the request is complete.


### Document upload recommendations

Follow these recommendations when uploading documents:

- Document quality:Use a valid, unexpired document.Use bright, indirect lighting to avoid glare, shadows, and reflections.Place the ID on a flat, contrasting background and clean the camera lens before capturing the image.Make sure the image is sharp, not blurry, with all edges fully displayed.
- Information consistency:The name on the document must exactly match the name on the Shopify account.The date of birth on the document must also match account details.For verification requests tied to a specific individual, their name will display in the first stage of the process. Ensure the documentation matches that name.
- Device, browser, and network:Confirm camera permissions are activated in the browser or mobile device settings.Use an up-to-date version of Chrome, Safari, or Firefox. If desktop verification fails, then try using a mobile device.Deactivate VPNs or proxies and ensure a stable internet connection during the upload.


### Troubleshooting IDV requests

If you can't open the verification flow, then try these troubleshooting steps:

- Sign out and back into your Shopify admin. If you're having trouble logging in, then review thetroubleshooting login guide.
- Try incognito mode or another device.
- Clear your browser cache and cookies.
- Verify the browser isn't set to block all cookies.
- Try using mobile data or another internet connection.
- Verify your browser is up to date.
- Verify you aren't using a Virtual Private Network (VPN) or have a firewall activated that blocks Shopify.

If your camera can't be detected or is blocked, then try the following troubleshooting steps:

- Check and allow camera permissions in your browser settings:Most browsers display a camera icon or lock icon in the address barFind the camera permissions in your browser's site settingsMake sure Shopify is granted access in the camera permissions
- Verify camera permissions in your operating system settings:Check your system's privacy or security settingsSearch for camera or media permissionsEnsure your browser is allowed to access the camera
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

If your documents don't match the name on the verification request, then contact Shopify Support. They can help update your Shopify Payments representative details.

### Log in and out of your Shopify account

*Source: https://help.shopify.com/en/manual/your-account/logging-in/log-in*


## Log in and out of your Shopify account

You can access your Shopify account by enteringhttps://www.shopify.com/logininto your desktop web browser. Alternatively, you can log in through theShopify appon your tablet or mobile device. You can also log in to the Shopify appusing your mobile device's biometrics. The Shopify app is compatible with iOS, iPadOS, and Android operating systems.


### Log in to your Shopify account

You can log in to your Shopify admin using your internet browser on a desktop, a tablet, or a mobile device. On tablet and mobile devices, you can also log in using theShopify app.

If you've logged in to your store on the same device before, then your store might already be listed on the login page. You can log in by selecting your store, and you aren't prompted to enter your email address.

If you want to log in to your Shopify admin on your tablet or mobile device without using the Shopify app, then you can use your internet browser and log in to your Shopify admin the same way as you log in on a desktop device.


##### Steps:

- Go to theShopify login page.
- Enter the email address that's associated to your Shopify account oruse one of the login servicesto log in.
- Enter your password, and then clickLog in.
- If you havetwo-step authenticationactivated on your Shopify account, then enter the authentication code using your authentication method, and then clickLog in.
- If you have multiple Shopify stores associated to your Shopify account, then select the store that you want to access.

- Open theShopify app, and then tapLog in.
- TapContinue.
- Enter the email address that's associated to your Shopify account oruse one of the login servicesto log in.
- Enter your password, and then tapLog in.
- If you havetwo-step authenticationactivated on your Shopify account, then enter the authentication code using your authentication method, and then tapLog in.
- If you have multiple Shopify stores associated to your Shopify account, then select the store that you want to access.

- Open theShopify app, and then tapLog in.
- Enter the email address that's associated to your Shopify account oruse one of the login servicesto log in.
- Enter your password, and then tapLog in.
- If you havetwo-step authenticationactivated on your Shopify account, then enter the authentication code using your authentication method, and then tapLog in.
- If you have multiple Shopify stores associated to your Shopify account, then select the store that you want to access.


### Log in to multiple Shopify accounts

You can log in to multiple accounts using a tablet or mobile device on the Shopify app. You can't log in to multiple accounts on a desktop device, you can only switch between different accounts.

After you log in to an account, it becomes your active account and you canswitch between your accounts


##### Steps:

- From theShopify app, tap the profile icon next to your store name.
- Tap your account.
- TapManage account.
- Tap your email address.
- TapLog in to another account>Continue.
- TapLog in to a different account.
- Enter your email address that's associated to the Shopify account oruse one of the login servicesto log in.
- Enter your password, and then tapLog in.
- Optional: When you havetwo-step authenticationactivated on your Shopify account, enter the authentication code using your authentication method, and then tapLog in.
- Optional: When you have multiple Shopify stores associated to your Shopify account, choose the store that you want to access.

- From theShopify app, tap the profile icon next to your store name.
- Tap your account.
- TapAdd store.
- TapLog in to a different account.
- Enter your email address that's associated to the Shopify account oruse one of the login servicesto log in.
- Enter your password, and then tapLog in.
- Optional: When you havetwo-step authenticationactivated on your Shopify account, enter the authentication code using your authentication method, and then tapLog in.
- Optional: When you have multiple Shopify stores associated to your Shopify account, choose the store that you want to access.


### Recover your Shopify login details

Review the following information to help you recover your login details:

- Forgot your password: If you forget your Shopify account password, then you canreset your password.
- Forgot your email address: If you forgot your email address, then trytroubleshooting. If you need to update the email address that's associated with your Shopify account, then contact Shopify Support.
- Other login issues: If you're experiencing different issues when trying to log in to your account, then try following thesetroubleshooting steps.


### Log out of a Shopify account

- From your Shopify admin, click the store name.
- ClickLog out.

- From theShopify app, tap the profile icon next to your store name.
- Tap your account.
- At the bottom of the page, tapLog out.
- TapLog out.

- From theShopify app, tap the profile icon next to your store name.
- Tap your account.
- At the bottom of the page, tapLog out.
- TapLog out.

### Using login services

*Source: https://help.shopify.com/en/manual/your-account/logging-in/login-services*


## Using login services

You can connect your Shopify account to an external login service, such as Apple, Facebook, or Google, to quickly and securely access your Shopify account. Login services can simplify access to your account and reduce the number of passwords you need to manage.

You can also activate the option to log in with Google Workspace, which simplifies the login process for you and your staff when you regularly use Shopify and Google Workspace apps, such as Google Docs or Google Calendar.


##### Tip

Learn aboutactivating two-step authenticationand securing logins.


### Connect your Shopify account to an external login service

You can connect your Shopify account to an external login service, such as Apple, Facebook, or Google, to quickly and securely access your Shopify account.


##### Steps:

- From your Shopify admin, click your store name in the top bar.
- Click your profile.
- In theLogin servicesection, clickConnect toyour desired social provider (Apple,Facebook, orGoogle).
- When prompted, sign in to the corresponding social provider to connect your account.

From your Shopify admin, click your store name in the top bar.

Click your profile.

In theLogin servicesection, clickConnect toyour desired social provider (Apple,Facebook, orGoogle).

When prompted, sign in to the corresponding social provider to connect your account.


### Activate login services for Google Workspace

You can use login services to log in to your Shopify admin usingGoogle Workspace. Your email address needs to be the same for both your Shopify staff and your Google Workspace account.

You need to be the store owner or a staff member with theExternal login servicespermission to activate or deactivate login services.


##### Steps:

- From your Shopify admin, go toSettings>Users.
- In theLogin servicessection, clickEditto view options for Google Apps.
- CheckEnable Google Apps for login.
- Enter your Google Workspace domain name.
- ClickSave.

From your Shopify admin, go toSettings>Users.

In theLogin servicessection, clickEditto view options for Google Apps.

CheckEnable Google Apps for login.

Enter your Google Workspace domain name.

ClickSave.


### Add staff for Google Workspace

You need toadd staffin your Shopify admin before they can log in to Shopify using Google Workspace.


##### Steps:

- Add staffin your Shopify admin.
- Verify that you're logged in to your Google Workspace account. Your email address needs to be the same for both your Shopify staff and your Google Workspace account.
- ClickLog into access your Shopify admin.


### Deactivate login services for Google Workspace

You can deactivate login services for Google Workspace, which removes the option for your staff to use Google Apps to log in to Shopify.


##### Steps:

- From your Shopify admin, go toSettings>Users.
- In theLogin servicessection, clickEditto view options for Google Apps.
- UncheckEnable Google Apps for login.
- Review the list of accounts set to lose access to your store after Google Workspace is deactivated, then confirm the list of accounts that can still log in using a Shopify email and password.
- ClickSave.

From your Shopify admin, go toSettings>Users.

In theLogin servicessection, clickEditto view options for Google Apps.

UncheckEnable Google Apps for login.

Review the list of accounts set to lose access to your store after Google Workspace is deactivated, then confirm the list of accounts that can still log in using a Shopify email and password.

ClickSave.

### Using passkeys

*Source: https://help.shopify.com/en/manual/your-account/logging-in/passkeys*

*No content extracted*

### Resetting passwords

*Source: https://help.shopify.com/en/manual/your-account/logging-in/reset-password*


## Resetting passwords

You can reset your login password if you forget it, or if you want to keep your account more secure by resetting it. If you have two-step authentication activated, then you'll need to verify your account. You can also update your password at any time from your Shopify account.

Your password must be at least eight characters, and can’t begin or end with a space.

Resetting your password removes any third-party login services, such as Sign in with Google or Sign in with Apple. After you reset your password, you can add your third-party login service again.

If you forgot your Shopify POS PIN, then you canchange your PIN.


### Reset your forgotten password

If you forgot your password and are logged out of your account, then you can reset your password. You'll need access to the email address on your Shopify account and any additional security measures, such as two-step-authentication, to reset your password.


##### Steps:

- From the Shopifylogin page, enter your store address and clickNext.
- Enter the email that you used to create your Shopify account, and then clickContinue with email.
- ClickForgot password?.
- Enter the email that you used to create your Shopify account.
- ClickReset password.
- You're sent an email with a link to reset your password. In the email, clickReset password.
- Enter your new password in theConfirm passwordfield.
- ClickReset password.
- Return to your Shopifylogin pageand log in with your new password.

- Open theShopify app, and then tapLog in.
- Enter the email that you used to create your Shopify account.
- TapContinue with email.
- TapForgot password?. If you can't access the email address, then change to your secondary email address.
- TapEmail password reset.
- You're sent an email with a link to reset your password. In the email, tapReset password.
- The password-reset screen opens in your iPhone's browser. Enter a new password.


##### Caution

Each of your passwords should be unique. Don't use the same password for more than one account, even if the accounts are related.

- Enter your new password again in theConfirm passwordfield.
- TapReset password.
- Return to the Shopify app and log in with your new password.

- Open theShopify app, and then tapLog in.
- Enter the email that you used to create your Shopify account.
- TapContinue with email.
- TapForgot password?. If you can't access the email address, then change to your secondary email address.
- TapEmail password reset.
- You're sent an email with a link to reset your password. In the email, tapReset password.
- The password-reset screen opens in your Android's browser. Enter a new password.


##### Caution

Each of your passwords should be unique. Don't use the same password for more than one account, even if the accounts are related.

- Enter your new password again in theConfirm passwordfield.
- TapReset password.
- Return to the Shopify app and log in with your new password.


### Reset your password

You can reset your password at any time from your Shopify account'sSecuritypage. If you have two-step authentication active, then you might need to perform additional verification.


##### Steps:

- From your Shopify admin, click your store name in the top bar.
- Click your profile, and then clickSecurity.
- In thePasswordsection, tapChange your password.
- In theChange your passworddialog, enter your current password, and then enter a new password, and the new password again to confirm.
- TapChange password.

From your Shopify admin, click your store name in the top bar.

Click your profile, and then clickSecurity.

In thePasswordsection, tapChange your password.

In theChange your passworddialog, enter your current password, and then enter a new password, and the new password again to confirm.

TapChange password.

- From yourShopify app, tap the icon next to your store name.
- Tap your name.
- TapManage account. It opens in your mobile browser.
- Tap theSecuritytab.
- In thePasswordsection, tapChange your password.
- In theChange your passworddialog, enter your current password, and then enter a new password, and the new password again to confirm.
- TapChange password.

- From yourShopify app, tap the icon next to your store name.
- Tap your name.
- TapManage account. It opens in your mobile browser.
- Tap theSecuritytab.
- In thePasswordsection, tapChange your password.
- In theChange your passworddialog, enter your current password, and then enter a new password, and the new password again to confirm.
- TapChange password.

### Switching between stores

*Source: https://help.shopify.com/en/manual/your-account/logging-in/shopify-admin-dropdown*


## Switching between stores

When you have multiple Shopify stores and organizations associated with the same email address, you can navigate between them after you log in to your Shopify admin.


#### Keep track of multiple stores

The store switcher contains the Shopify stores where you have an account with the same email address.

To help make your stores more secure, you and each user in your store need toverify your email addressfor each store. When your email is verified on a store, you can switch to other stores.

The store switcher doesn't include any stores that are frozen,paused, orclosed. If you re-activate a frozen, paused, or closed store, then that store will be re-added to the list of available stores.


#### Support for two-step authentication and external login services

The store switcher supports bothtwo-step authenticationandexternal logins using GSuite.

If you have activated these features for your store, then you can be asked for your passcode (two-step authentication) or to log in to your external service, such as GSuite, when you navigate to a store.


### Add stores to your Shopify app store list

Before you can switch stores in theShopify app, you need to add stores to your store list.


##### Steps:

- From theShopify app, tap.
- Tap the store name, and then tapAdd or remove stores.
- Select which stores you want to add by tapping the toggle button.

Now you canuse the store switcher to change between stores.


### Using the store switcher to change between stores

You can use the store switcher to navigate to stores where you have accounts with the same email address.

Before you begin, make sure that your email address is the same across your stores. You also need toverifyyour email address for each store.


##### Steps:

- Log into the Shopify admin of one of your stores.
- Click the name of your store.
- Select a different store to view.

- From theShopify app, tap.
- Tap the store name and select a different store to view.

- From theShopify app, tap.
- Tap the store name and select a different store to view.


### Switching stores in the Shopify Help Center

To use theChat with usbutton and connect with Shopify Support, you must be logged in to the correct store.


##### Steps:

- Confirm that you'relogged into the Shopify admin of one of your stores.
- Click the name of your store.
- ClickSwitch store.
- Select a store.


### Troubleshooting common issues

The following is a list of some common issues that can occur when you use the store switcher to navigate between your stores:


#### Why is one of my stores missing?

If your store switcher dropdown list is missing a store, then check that your account in that store uses the same email address as your other stores. The store switcher uses your email address to identify the stores where you have accounts.


#### Why do I keep being asked to verify my email address?

If your email address is not verified on a store, you're asked to verify it (even if you've already verified it on another one of your stores). You need to complete the verification steps for each store associated with an email address. After the email address is verified on all your stores, you can switch to other stores and won't be prompted to verify again. Learn how toverify your email address.


#### Why do I always have to re-enter my password?

If you have a Shopify Plus store where you haven't verified your email address, then when you select it from the store switcher you're asked for its password. Learn how toverify your email address.


#### Why can I only see 500 stores?

500 stores is the maximum amount that can be displayed in the menu. If you have more than 500 stores in your organization, then you can use the search feature to switch to a store that isn't listed.

### Setting up a Shopify ID

*Source: https://help.shopify.com/en/manual/your-account/logging-in/sso-migration-guide*


## Setting up a Shopify ID

A Shopify ID (also known as single login, single sign-on, or SSO) includes your email address and a password. You use your Shopify ID to log in to all the stores, programs, and resources on Shopify to which you have access. A Shopify ID belongs to an individual user, and not to a store. Each user must create and use their own Shopify ID to access any store, Shopify Academy, the Partner Dashboard, or the Shopify Community forums.

It takes only a moment to review your stores and set up your Shopify ID. After the setup is complete, you will use this email address and password any time you log in.


### Benefits of a Shopify ID

The Shopify ID simplifies logging in, and offers the following benefits:

- You can switch between your stores faster.
- You can log in less often.
- You have only one password to remember for all Shopify products.

All staff need to set up a Shopify ID for their own individual accounts. They'll be prompted to do so when they log in.

Using a Shopify ID doesn't affect the following settings or actions:

- Access to Shopify POS. Your staff still use a PIN to log in
- Store settings or Partner Dashboard settings
- Customer accounts


### Before you start

You're prompted to set up a Shopify ID only when you use the same email address for more than one store, program, or resource. To view which email address you use for a store, check your account settings. Make sure that you use the same email address for any store, program, or resource that you want to access with the same Shopify ID. Review the following considerations:

- If you use the same email address for stores that you don't want to include in the Shopify ID, then you shoulduse a different email addressfor those stores. A good way to double check this is by reviewing your list of stores in thestore switcher. This is the same as the list of stores that display when you set up the Shopify ID.
- If you currently share login credentials with your staff, or if staff share login credentials with each other, then make sure thatyou send all staff an invitationto create their own Shopify ID. It's important for your store security that all staff have their own Shopify ID. Otherwise, staff who have your Shopify ID login credentials will effectively have store owner permissions to all your stores that you log in to with that ID.
- If you use a password manager, then make sure that you have access to its settings so that you can update your password, if necessary.
- If you have activated two-step authentication, then make sure that you still have access to the phone number or authenticator application that you used. Authentication is required as part of the Shopify ID setup process.
- If you have an unverified email address, then you need toverify your emailbefore you set up a Shopify ID.

You can make changes to staff in your Shopify admin atSettings>Users and permissions.


### Set up a Shopify ID


##### Note

After you've set up a Shopify ID, it isn't easy to go back to separate logins, or to remove a store from the Shopify ID. Make sure that before you start, you change the email addresses for the stores that you don't want to include when you set up the Shopify ID.


##### Steps:

- Log in to a Shopify store that shares the same email address as your other stores.
- After you log in, you're presented with a list of stores and services that are associated with that email address. Review the stores to make sure that you want to set up a Shopify ID for all the stores.
- ClickSet up Shopify ID.
- Enter your current password for that store.

- If you havetwo-step authenticationset up for some stores that are associated with this email address, then you need to authorize these stores before proceeding.

- Create a new password. This email and password combination is the one that you use to log in to all the stores that are included in the Shopify ID.
- Recommended: Set uptwo-step authenticationfor your Shopify ID. This is the best method to ensure that your store remains secure.

After you complete these steps, you use the Shopify ID to log in to your Shopify stores, programs, and resources.


#### Example

Fatima works at StoreCo, and has staff permissions for three different Shopify stores: StoreCo1, StoreCo2, and StoreCo3.

When Fatima logs into StoreCo3, the prompt to set up a Shopify ID displays. After Fatima completes the process, she has one Shopify ID with a single email and password combination that she can use to access all three stores.


### Add a new store to your existing Shopify ID

When you create a new store by using the email address that you've already used for a Shopify ID, you can add or merge your login information for your new store.

If you want to use your existing login credentials to log in to the new store, then enter the password for your new store. If you want to use a different login for your new store, then clickRemind me laterto log in to your store without merging your stores. After you've logged in to your store, you can change your email address settings on theSettings>Users and permissionsin your Shopify admin.


### FAQ

- I only have one store. Does this affect me at all?
- How do I know which stores will be accessed by a Shopify ID?
- Can I exclude stores from being accessed by a Shopify ID?
- My list is missing a store. How can I add it to a Shopify ID?
- Will my orders, products, or billing settings be combined, too?
- Will this change my staff permissions?
- What if more than one staff shares the same account?
- Can I skip this process?
- How do I log in after setting up a Shopify ID?
- If I use a password manager, then how will this affect me?
- Can I set up a Shopify ID on behalf of my staff?
- Can I require my staff to use multi-factor authentication?
- Can I remove staff from a store if the accounts are no longer active?
- Related links


#### I only have one store. Does this affect me at all?

Yes, though no action will be required on your part. If you have only one store, then
a Shopify ID is created for it automatically. This means that if you add new stores and services in the future, then you can use the same Shopify ID to access them.

If you have one store, but you also use other programs or resources, such as Shopify Partners or Shopify Community, then you are prompted to create a Shopify ID.


#### How do I know which stores will be accessed by a Shopify ID?

The stores that display in yourstore switchercan be accessed by using a Shopify ID.

If you haven't set up your Shopify ID yet, then you will have the opportunity to review a list of stores when you are prompted to set up a Shopify ID.


#### Can I exclude stores from being accessed by a Shopify ID?

Yes. When you're prompted to set up a Shopify ID, you can exclude stores by clicking…next to the store name. You can then change the email address for the excluded store to a different email address. You can also skip stores for which you cannot complete two-step authentication.


#### My list is missing a store. How can I add it to a Shopify ID?

If your list is missing a store, then that means it's associated with another email address. After you finish setting up your Shopify ID for your other stores, then you can add a missing store to your Shopify ID.


#### Will my orders, products, or billing settings be combined, too?

No. All the information within your Shopify admins remains separate and unchanged. Your Shopify ID only affects your login credentials. This includes your username, password, and two-step authentication settings.


#### Will this change my staff permissions?

No. The permissions that you've granted your staff are still granted on a store-by-store basis. The Shopify ID does not grant your staff any additional permissions.

If you share your Shopify ID with other people, then they can access anything that your Shopify ID has access to. We recommend that you keep your Shopify ID private and secure, and never share it with anyone else.


#### What if more than one staff member shares the same account?

Before you remove the shared staff account,create a separate accountfor each active staff. Partners should use acollaborator account.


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

Yes.Eligible userscanremove users.


### Related links

- Logging in to Shopify
- Managing your Shopify account
- Secure your account with two-step authentication

### Troubleshooting login

*Source: https://help.shopify.com/en/manual/your-account/logging-in/troubleshooting-login*


## Troubleshooting login

This guide helps you troubleshoot common login issues for your Shopify account. If you're staff on a store and are having trouble logging into a store or organization, then you must contact the store owner or organization owner to help you get access to the store again. Shopify Support can only assist the store owner or organization owner with login issues.

Complete the general troubleshooting steps first, and then select the specific issue you're experiencing. If you continue to have problems after completing these steps, then contact Shopify Support.

To help ensure you have access to your account,set up one or more backup authentication methodson your account. You can use the backup methods to access your account in cases where the default method fails. You can alsoretrieve and save recovery codesto access your account when another method fails.


### Step 1: General troubleshooting

If there was a recent event on the status page that's now resolved, then you try the following local troubleshooting steps first to remove the error from your browser cache or cookies. These steps can also help resolve most login issues:

- Try incognito mode, another device, or theShopify app.
- Clear your browser cache and cookies. Recent events listed on theShopify status pagecan be stored in your cache and cookies, causing the issue to still occur. Clearing your cache and cookies can resolve that issue. If you're logged in to the Shopify Help Center with your Shopify account, then clearing your browser cache and cookies logs you out of your account.
- Try using mobile data or another internet connection.
- Verify your browser is up to date.
- Verify the browser isn't set to block all cookies, because some apps and websites might not display correctly without cookies.
- Verify you aren't using a Virtual Private Network (VPN) or have a firewall activated that blocks Shopify.

If you still experience the issue on other devices, browsers, or internet connections, then the issue might not be local.


### Step 2: Select the login issue

If you have two-step authentication activated on your store, then you might get a prompt to enter a 6-digit code. The code is then sent to the authentication method you set up. Learn more aboutlogging in using two-step authentication.


##### Steps:

- If you aren't receiving the SMS text with the code, then contact your mobile service provider to verify that your messages are getting to your mobile device.
- Verify that your mobile device time settings are accurate as mismatched time can cause authentication codes to fail.
- Restart your mobile device to help SMS texts come through.
- If you can't access the authentication method and set up abackup authentication method, then use the backup method.
- If you don't have access to any of your two-step authentication methods, then locate your recovery codes from the two-step authentication setup process. If you haven't updated the name of the file, then it's namedshopify_recovery_codes.txt. These recovery codes are 12 digits instead of the 6-digit code, but work in the same way.


```
shopify_recovery_codes.txt
```

If you haven't logged into your account in some time, then you might be prompted to enter a 10-digit code. The 10-digit code is sent to the email associated with your account and is valid for 30 minutes.


##### Steps:

- Check your email inbox for the 10-digit code.
- If the email isn't in your inbox, then review your spam or filtered email folders.
- If you're having trouble receiving the email or the code expired, then clickResend codefrom the login page or attempt to login again to resend the code.
- If you have more than five unsuccessful attempts, then you might be locked out of your account for 30 minutes as a security measure. Wait 30 minutes before trying again.

If you have multiple emails and forgot the specific email associated with your account or have forgotten your store URL, then you can use the Store Recovery page to find your account.


##### Steps:

- Visit theStore Recovery page.
- Enter your email address, and then clickEmail store details.
- Check your inbox for an email with all stores and the store URLs associated with that email address.
- If the store isn't on the list, then try another email address on theStore Recovery page.
- If you've tried every email address and still aren't finding the correct store, then proceed to Step 3 to contact Shopify Support.

If you no longer have access to your email account and you're the store owner or organization owner, then proceed to Step 3 to contact Shopify Support.

If you forgot your password for your store, then you can reset it using the password reset process. Learn more aboutresetting passwords.


##### Steps:

- ClickForgot password?from the login page to reset your password.
- Check your email for a password reset link. The reset link is valid for 48 hours.
- If the reset link expired, then clickForgot password?again to receive another reset link.
- If the email isn't in your inbox, then review your spam or filtered email folders.
- If during this process you remember your password, then you can ignore the reset email and it won't impact your login credentials.

If you recently accessed the account with the same credentials and those credentials are no longer working, then verify that no one else has access to your account to make changes to your login credentials.

Your login credentials are your identity in the digital world and should be kept private and confidential. If you're concerned about a suspicious email or URL that you clicked before you started having login issues, then it could bephishing, vishing, or smishing.

Activating two-step authenticationhelps reduce the likelihood that someone who has acquired your login credentials will cause damage to your store. Learn more aboutaccount security best practices.

If you suspect your account has been compromised and you can't access your account to log in, then proceed to Step 3 to contact Shopify Support.

If you can log in but a message displays that your account is locked, or you receive a message that the login process went wrong and your shop is unavailable, then your account might be locked for account security and other reasons.


##### Steps:

- Try the general troubleshooting steps in Step 1 to verify the message isn't due to local issues.
- Check for emails from Shopify in your inbox, spam, or filtered folders.
- If you've received an email, then respond to that email.
- If you haven't received an email, then proceed to Step 3 to contact Shopify Support.

If you're having trouble resetting your password or have run out of password reset attempts, then try the following troubleshooting steps.


##### Steps:

- Try logging in with a different browser.
- Try logging in using incognito or private browsing mode.
- Try using a different internet connection.
- If you've exceeded the number of attempts, then wait the designated time period as indicated on the reset page before trying again.

You can also try sending a password reset by entering your email in thepassword recovery field.

If you're still unable to reset your password after trying these steps, then wait 24 hours before attempting again, or proceed to Step 3 to contact Shopify Support.


### Step 3: Contact support

If you continue to have trouble logging in after completing the troubleshooting steps, then contact Shopify Support. When contacting support, include the following information:

- The specific error message you're receiving (if any)
- The troubleshooting steps you've already tried
- Whether you're the store owner or organization owner
- Whether you have access to your email account associated with the store

If you can't locate your recovery codes and don't have access to your two-factor authentication method, then contact Shopify Support.

If you aren't receiving password reset emails, then contact Shopify Support.

If you continue to have trouble logging in with an inactive account code or receiving the email with the code, then contact Shopify Support.

### Securing your account with two-step authentication

*Source: https://help.shopify.com/en/manual/your-account/logging-in/two-step-authentication*


*This section contains 12 subsection(s)*

## Managing your Shopify account

*Source: https://help.shopify.com/en/manual/your-account/manage-account*


## Managing your Shopify account

You can manage your Shopify account bylogging into your Shopify account, or from theShopify adminof a store that's connected to your account. Your Shopify account has the following two pages:

- TheGeneralpage contains settings for your account details, such as name and email, and Shopify admin preferences, such as language.
- TheSecuritypage contains account security settings. You can manage security settings, such as recovery codes and two-step authentication, on theSecuritypage of your Shopify account. Learn more aboutsecurity settings for you Shopify account.

You can perform the following actions from theGeneralpage of your Shopify account:

- Update, edit, or remove yourShopify account detailsin theDetailssection.
- Set up or manage alogin servicein theLogin servicesection.
- View all of your stores connected to your Shopify account from theStoressection. ClickView all storesto view all stores.
- Accessadditional Shopify resources, such as the Help Center, in thePrograms and resourcessection.
- Manage yourShopify admin language preferencesin thePreferred languagesection.
- Update yourShopify account's timezonein theTimezonesection.


### Update your Shopify account details

You can update your Shopify account details from theDetailssection of theGeneralpage of your Shopify account. You can upload or edit a profile photo, update your first name, last name, or email address, and add or update a phone number.

The following account details are required:

- First name
- Last name
- Email

The following account details are optional:

- Profile photo
- Phone number

The phone number and email address in your Shopify account isn't the same as the customer facing phone number or email in stores connected to your account. To edit the contact details in a Shopify store connected to your account, refer toManaging store details.


##### Steps:

- From your Shopify admin, click your store name in the top bar.
- Click your profile.
- In theDetails section, update any of the following details:

From your Shopify admin, click your store name in the top bar.

Click your profile.

In theDetails section, update any of the following details:

- To add or replace your profile picture, clickUpload photo.
- To update your first name, last name, or both, enter a new name in the appropriate field. Your first and last name should match your government-issued ID.

- ClickSave.

- From theShopify app, tap your store icon.
- Tap your username and email address.
- TapManage account.
- In theDetails section, update any of the following details:

- To add or replace your profile picture, tapUpload photo.
- To update your first name, last name, or both, enter a new name in the appropriate field. Your first and last name should match your government-issued ID.

- TapSave.

- From theShopify app, tap your store icon.
- Tap your username and email address.
- TapManage account.
- In theDetails section, update any of the following details:

- To add or replace your profile picture, tapUpload photo.
- To update your first name, last name, or both, enter a new name in the appropriate field. Your first and last name should match your government-issued ID.

- Tap✓.


#### Update your email address

Your account email address is the email address that you used to sign up for Shopify. Use this email address to log in to your Shopify account.

If you're the store owner, or have a role with the storeView billing and receive billing emails,then this is the email address that you use to log in to the Shopify admin. This email address is used to contact you about your Shopify account, and is separate from the store email address that your customers use to contact you.

Bills are emailed to the Shopify account email of the store owner, organization owner and to any users who have thestoreView billing and receive billing emailspermission, or theorganizationBillingpermission.

To change the email address that you use to log in to your Shopify admin or to receive bills, you need to update your Shopify account email. Your email address is updated for all the stores that are linked to your Shopify account.


##### Steps:

- From your Shopify admin, click your store name in the top bar.
- Click your profile.
- In theDetails sectionnext to your email address, clickUpdate.
- In theVerify your passworddialog, enter your current password and then clickNext.
- In theNew emailfield, enter your new email address.
- ClickChange email.

From your Shopify admin, click your store name in the top bar.

Click your profile.

In theDetails sectionnext to your email address, clickUpdate.

In theVerify your passworddialog, enter your current password and then clickNext.

In theNew emailfield, enter your new email address.

ClickChange email.

- From theShopify app, tap your store icon.
- Tap your username and email address.
- TapManage account.
- In theDetails sectionnext to your email address, tapUpdate.
- In theVerify your passworddialog, enter your current password and then tapNext.
- In theNew emailfield, enter your new email address.
- TapChange email.

- From theShopify app, tap your store icon.
- Tap your username and email address.
- TapManage account.
- In theDetails sectionnext to your email address, tapUpdate.
- In theVerify your passworddialog, enter your current password and then tapNext.
- In theNew emailfield, enter your new email address.
- TapChange email.


#### Add, edit, or remove a phone number

You can add an optional phone number to your Shopify account.

- To add a phone number, clickAdd. Select your country code, and then enter your phone number.
- To update your phone number, clickUpdate.
- To remove the phone number, clickRemove.

- From your Shopify admin, click your store name in the top bar.
- Click your profile.
- In theDetails sectionnext to the phone number field, do any of the following:

From your Shopify admin, click your store name in the top bar.

Click your profile.

In theDetails sectionnext to the phone number field, do any of the following:

- To add a phone number:ClickAdd.In theAdd phone numberdialog, select your country code, and then enter your phone number.ClickAdd.
- To update a phone number:ClickUpdate.In theUpdate phone numberdialog, select your country code, and then enter your phone number.ClickUpdate.
- To remove a phone number:ClickRemove.In theRemove phone numberdialog, clickRemove.

- ClickSave.

- From theShopify app, tap your store icon.
- Tap your username and email address.
- TapManage account.
- In theDetails sectionnext to the phone number field, do any of the following:

- To add a phone number:TapAdd.In theAdd phone numberdialog, select your country code, and then enter your phone number.TapAdd.
- To update a phone number:TapUpdate.In theUpdate phone numberdialog, select your country code, and then enter your phone number.TapUpdate.
- To remove a phone number:TapRemove.In theRemove phone numberdialog, tapRemove.

- TapSave.

- From theShopify app, tap your store icon.
- Tap your username and email address.
- TapManage account.
- In theDetails sectionnext to the phone number field, do any of the following:

- To add a phone number:TapAdd.In theAdd phone numberdialog, select your country code, and then enter your phone number.TapAdd.
- To update a phone number:TapUpdate.In theUpdate phone numberdialog, select your country code, and then enter your phone number.TapUpdate.
- To remove a phone number:TapRemove.In theRemove phone numberdialog, tapRemove.

- Tap✓.


### Update your timezone

You can update your timezone in theTimezonesection. This timezone setting applies to your Shopify account.

To set the timezone for a store that's connected to your Shopify account, go to theSettings>Generalpage in the store's Shopify admin. Learn more aboutupdating your store's timezone.

- From your Shopify admin, click your store name in the top bar.
- Click your profile.
- In theTimezonesection, select a timezone from the drop-down menu.
- ClickSave.

From your Shopify admin, click your store name in the top bar.

Click your profile.

In theTimezonesection, select a timezone from the drop-down menu.

ClickSave.

- From theShopify app, tap your store icon.
- Tap your username and email address.
- TapManage account.
- In theTimezonesection, select a timezone from the drop-down menu.
- TapSave.

- From theShopify app, tap your store icon.
- Tap your username and email address.
- TapManage account.
- In theTimezonesection, select a timezone from the drop-down menu.
- Tap✓.

## Managing your Shopify billing

*Source: https://help.shopify.com/en/manual/your-account/manage-billing*


*This section contains 13 subsection(s)*

### Charges on your Shopify bills

*Source: https://help.shopify.com/en/manual/your-account/manage-billing/billing-charges*


*This section contains 6 subsection(s)*

### Types of charges on your Shopify bills

*Source: https://help.shopify.com/en/manual/your-account/manage-billing/billing-charges/types-of-charges*


*This section contains 13 subsection(s)*

### Shopify billing and tax responsibilities

*Source: https://help.shopify.com/en/manual/your-account/manage-billing/billing-charges/types-of-charges/taxes*


*This section contains 7 subsection(s)*

### Understanding billing implications before pausing or deactivating your Shopify store

*Source: https://help.shopify.com/en/manual/your-account/manage-billing/billing-considerations-pause-deactivate-store*


## Understanding billing implications before pausing or deactivating your Shopify store

If you're thinking aboutpausingor completelydeactivatingyour Shopify store at the end of your current billing cycle, then it's important to understand the billing implications involved. These considerations help you transition smoothly and manage the financial risks linked to altering the status of your store.

After your store is deactivated at the end of your current billing cycle, you canview your Shopify billswithout reactivating it.


##### Caution

Before you deactivate or pause your store, make sure that you review and understand theterms of service.


### What happens to your subscription when you deactivate your Shopify store

If you're thestore ownerand your store is eligible for deactivation, then you can cancel your subscription and your store automatically deactivates at the end of your current billing cycle through your Shopify admin.

Deactivating your store will automatically cancel your current Shopify subscription at the end of your current billing cycle. This means that if you choose to cancel your Shopify plan today and your billing cycle ends on November 25, then your store will be deactivated on November 25.

If your store is on the Plus plan, then contact a Merchant Success Specialist to proceed with the cancellation.


#### What happens to your credits if you deactivate your store

If you deactivate your store, then any credits on your account remain available for 60 days. During this period, you can choose to reopen your store and use your credits. After 60 days, any unused credits will expire and be removed from your account.


### Handling post-deactivation invoices

Afterdeactivating your store, you might still receive invoices for the following reasons:

- Third-party charges: Charges from third-party services such as apps or domains that are billed externally.
- Chargebacks: Possiblechargebacksfrom past transactions.
- Other Shopify stores: Charges from another Shopify store that you might own. Learn how to investigateunknown charges.


### Handling pending Shopify Payments payouts after store deactivation

Even if you deactivate your Shopify store, any pending payments from Shopify Payments will continue to be processed. These funds will be sent to the bank account on file according to your selectedpayout schedule.

Should these payouts fail for any reason after your store has been deactivated, you won't have access to your Shopify admin to address the issue. This includes any negative payouts that might occur as a result of chargebacks. In such cases, reactivating your store is necessary to troubleshoot or modify payout settings.


### Handling chargebacks in deactivated Shopify stores

Even after deactivating your Shopify store,chargebackscan still be filed against transactions made before the deactivation.

If your store is deactivated, then you lose access to your Shopify admin at the end of your current billing cycle, preventing you from submitting evidence to contest chargebacks.

To address any chargebacks effectively, you would need to reactivate your store to gain the necessary admin access to submit your defense.


### Reactivate your Shopify store

If you deactivated your store and haven't reached the end of your current billing cycle, then you canreactivate your plan. If your store has been deactivated, then you can reactivate your store after resolving billing issues.


##### Steps:

- As the account owner or store owner, log into your Shopify admin account.
- Before you canreactivate your store, ensure that all outstanding charges are paid.
- During the reactivation process, choose a Shopify plan suitable for your business needs.
- Add or update your payment method to continue with the reactivation of your store.


### Reactivating your store during an ongoing billing cycle

If you reactivate your store in the middle of a billing cycle that hasn't ended yet, then you won't be charged again for reactivating. This applies to both monthly and annual subscription plans. You've already paid for the billing cycle up to a specific date, so you won't be billed again until your next regular billing date.

For example, if you cancel your store and then reactivate it within 30 days of your most recent bill, then you won't be billed again until your next scheduled billing date. If you're on an annual plan and reactivate during the period you've already prepaid for (before your annual subscription renews), then your original annual cycle resumes and you won't be charged until your next renewal date.


### Reviewing outstanding balances before deactivating your Shopify store

It's important to review any outstanding balances, including transaction fees, shipping label charges, orapp subscriptions, before your store deactivates at the end of your current billing cycle. This step prevents unexpected charges in the future.

For a detailed view of your current financial obligations, check yourcurrent Shopify bill. When using the Shopify app, the total outstanding balance displays before cancelation.

If no outstanding charges are found, then no final invoice is issued upon deactivation.


### Managing third-party app subscriptions when deactivating or pausing your Shopify store

Deactivating or pausing your Shopify store doesn't automatically cancel any third-party app subscriptions that use your payment information. These apps will continue to bill you unless you take action.

To avoid ongoing charges from these third-party services after store deactivation or pausing, you need to manually cancel each subscription. Ensure that you follow the specific cancelation procedures advised by each app provider.

For guidance on how to uninstall apps from your Shopify store, which might be necessary before canceling some subscriptions, visituninstalling apps.

Learn more aboutdeactivating a store with pending app charges.


### Effect of store deactivation or pausing on Shopify financial products

If you're using any Shopify financial products such asShopify Balance,Shopify Capital, orShopify Credit, then deactivating or pausing your store will impact your ability to access and use these products.

You might lose access to these financial tools while your store is paused or deactivated. Usability of these financial services might also be restricted or unavailable during this period.


### Understanding billing on Shopify's Pause and Build plan

ThePause and Buildplan allows you to temporarily pause your store operations while maintaining an active storefront. However, the sales function is deactivated, which means customers cannot complete purchases during this period.

You pay a reduced monthly fee under this plan, making it a cost-effective option if you're not fully operating your store. When deciding to resume full operations, you will need to select a new Shopify plan because the previous subscription agreement will no longer be applicable.

When your store is on the Pause and Build plan, third-party apps that were active prior to pausing your store might continue to incur charges. To prevent unwanted charges, it's important to review and possibly cancel individual third-party app subscriptions that you don't need during the pause period.


### Export your billing and payout histories

You canexport your billing historydirectly from the Shopify admin. This action allows you to save and review all bill-related transactions associated with your account.

If you use Shopify Payments, then you canexport your payout history and transaction detailsfor your records.


### Managing domains when deactivating your Shopify store

If you have a third-party domain linked to your Shopify store, and you'll no longer be using the domain, then visit your domain provider's website and manually turn off the auto-renewal feature. This prevents the domain from being automatically renewed and billed to you after deactivating your store.

If you purchased your domain through Shopify, and you want to maintain ownership of the domain, then you shouldtransfer it to a third-party domain provider.


### Managing gift cards and advanced purchase options in deactivated Shopify stores

Continuing obligations might exist for gift cards sold before deactivating your store. To manage outstanding gift cards,export the gift card CSV filefrom your Shopify admin. This file provides all necessary details to resolve any remaining balances or issues with the cards.

Products sold under subscriptions, preorders, or similar arrangements might also have unresolved orders after store deactivation. Address these outstanding orders andissue any refundspromptly.


### Erasing personal data from a deactivated store

If you choose todeactivate your store, then your store's information is guaranteed for 2 years, in case you decide to re-open your store. However, you can request the deletion of the personal data of your customers from your deactivated store before that timeframe.

Review the following considerations before requesting that your data be deleted:

- Data can only be deleted from adeactivated store.
- Deleting data applies to only the store you request to be deleted. If you have other active or inactive Shopify stores, then data in those stores isn't deleted.
- After data is deleted, it isn't recoverable and the store can't be re-opened.
- Only thestore ownercan request the deletion of a store's data. No other staff member can submit the request on the store owner's behalf.

To submit your request to delete your store's personal data, contact Shopify Support. Data is deleted within 14 days after a request is completed.


##### Note

If you change your mind about deleting the data, then you must contact Shopify Support again before 14 days has passed to stop the data deletion process. After 14 days, your store's data is deleted and isn't recoverable.

### Navigating Shopify billing extensions and payment policies

*Source: https://help.shopify.com/en/manual/your-account/manage-billing/billing-extensions*


## Navigating Shopify billing extensions and payment policies

Shopify doesn't grant extensions or grace periods for bill payments. Ensure that your billing information and payment methods are up-to-date to avoid service disruptions.

Refer to the Shopify Terms of Service for more details onpayment of fees and taxes.


### Navigating the end of a free trial or promotional pricing period on Shopify

Shopify doesn't extend or reset free trials or promotional pricing. When you useShopify during a free trial or promotional pricing period, fees for any added apps still apply.

After your trial or promotional period ends, you need to choose a paid plan to continue using Shopify's services. If you decide not to continue with your store, then make sure tocancel your subscription and any app-related chargesbefore the next billing cycle to avoid unexpected charges.


### Handling of payment failures on Shopify accounts

If a payment can't be processed using an authorized payment method, then Shopify attempts to process the payment again using any of your authorized payment methods. Failure to process payment within 28 days from the first attempt might lead to your store being frozen and services suspended. Your account will be reactivated upon payment of any outstanding fees, plus the fees for the next billing cycle. Refer to the Shopify Terms of Service for more details onpayment of fees and taxes.


### Preventing disruptions due to payment method failures

It's important to keep your payment methods up-to-date and ensure sufficient funds are available. Additionally, monitoring your billing date and setting reminders can help prevent unexpected disruptions.


### Addressing discrepancies in billed fees

After receiving an invoice to review and raise any issues regarding the billed subscription fees. Contact Shopify Support immediately if you notice discrepancies or have any billing concerns.


### Refund eligibility in the event of a billing discrepancy

Shopify's Terms of Servicedon't allow for refunds. However, if there is a proven error, then you can discuss this with Shopify Support immediately to review and address the specific issue with your bill.


### Consequences of not resolving outstanding fees

You can't access your account or storefront during the period of suspension caused by unpaid fees. If outstanding fees remain unpaid for 60 days following the date of suspension, then Shopify reserves the right to terminate your account as per theShopify's Terms of Service. Learn more abouthandling your Shopify store termination.


### Reactivating an account due to non-payment

To reactivate your suspended account, you must clear any outstanding fees and also pay for the upcoming billing cycle. Access to your account and storefront will be restored upon settling these payments and updating your payment information. If you're still having difficulties accessing your online store, then you can contact Shopify Support. Refer to the Shopify Terms of Service for more details onpayment of fees and taxes.


### Troubleshooting billing issues after payment

If you've paid your bill but are still experiencing issues with your online store, then consider the following information:

- Payment processing delay: It might take some time for payments to process and for your store to reactivate.
- Local troubleshooting: The issue might be local to your device or connection. Check your browser settings, internet connection, or try accessing your store from a different device. Refer to thelocal troubleshooting steps for guidance.

For detailed payment method troubleshooting, refer toAvailable payment methods for your Shopify bills.


### Reactivate your store

After you resolve billing issues, you can reactivate your Shopify store. If you had payment issues and your account was frozen, then you can unfreeze your account.


##### Steps:

- Log in: Log in to your Shopify admin as the account owner or store owner.
- Clear outstanding charges: Ensure that all unpaid charges and the next billing cycle fees are paid before proceeding with reactivation.
- Choose a plan: Select a suitable Shopify subscription plan during the reactivation process.
- Update payment information: Add or update your payment method to complete the reactivation of your store.

If you're still having difficulties accessing your online store, then you can contact Shopify Support.

### Managing your Shopify bills

*Source: https://help.shopify.com/en/manual/your-account/manage-billing/managing-your-bills*


*This section contains 5 subsection(s)*

### Upcoming and past Shopify bills

*Source: https://help.shopify.com/en/manual/your-account/manage-billing/managing-your-bills/viewing-your-bills/upcoming-past-bills*


## Upcoming and past Shopify bills

The information in your upcoming and past bills can help you understand your Shopify billing and manage your finances effectively. You can view any charges that are included in your upcoming bills. This can include charges that are triggered by yourbilling threshold. You can also review the billing history of your Shopify account.


### View your upcoming Shopify bill

An upcoming bill in your Shopify admin contains the following details:

- The date range of theCurrent billing cycle
- TheRunning totalamount of the bill
- The payment method that you use to pay your Shopify bills
- The amount that's left until you reach your billing threshold
- A breakdown of the specific charges within the billing cycle


##### Steps:

- From your Shopify admin, go toSettings>Billing.
- In theCurrent billing cyclesection, clickView current charges.

From your Shopify admin, go toSettings>Billing.

In theCurrent billing cyclesection, clickView current charges.


### View your past Shopify bills

In thePast billssection, you get an overview of your previous Shopify bills. You can use theSearch and filterbutton to search for specific bill numbers.

A past bill in your Shopify admin contains the following details:

- The 9-digit bill number, beginning with #, which also displays on your banking statement
- The payment status of the bill
- The date that the bill was issued on
- The total amount of the bill
- The payment timeline for the bill
- A breakdown of the specific charges within the bill


##### Steps:

- From your Shopify admin, go toSettings>Billing.
- In thePast billssection, click a bill to view its details.

From your Shopify admin, go toSettings>Billing.

In thePast billssection, click a bill to view its details.

### Paying your Shopify bills

*Source: https://help.shopify.com/en/manual/your-account/manage-billing/paying-your-bills*


*This section contains 5 subsection(s)*

### Paying Shopify bills in your local currency

*Source: https://help.shopify.com/en/manual/your-account/manage-billing/paying-your-bills/managing-payments/local-currency*


## Paying Shopify bills in your local currency

For accounting reasons, most Shopify bills are charged in US dollars, but merchants in some supported countries can be charged in their local currency. When your bills are issued in your local currency, it can reduce the amount that you pay in currency exchange fees. You can also predict some recurring expenses, such as your Shopify subscription cost, more easily because it's priced at a set cost in your local currency.


##### Note

Local currency billing isn't available to stores that are on the Plus plan. If your store is on the Plus plan, then your bills, billing preferences, and payment methods are managed inOrganization settings.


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


##### Note

In Australia (AUD) and Japan (JPY), you can use only a supported credit card for local currency billing. To use PayPal to pay your Shopify bills in Australia or Japan, you need to set your billing currency to USD.


### Change your billing currency

If you're located in an eligible country or region, then you can change your billing currency. Changes to your billing currency are applied on your next billing cycle. Any outstanding charges are billed in your original currency and any remaining credits are converted to your new currency.


##### Note

Changes to and from INR currency in India are restricted until any outstanding invoices are settled. Before you change to INR, ensure that your store's billing address and payment method meet theguidelines for account billing for India.


##### Steps

- From your Shopify admin, go toSettings>Billing.
- ClickBilling profile.
- In theAddress and currency>Currencysection, clickManage.
- In theChange currencydialog, select your new billing currency.
- ClickConfirm.

From your Shopify admin, go toSettings>Billing.

ClickBilling profile.

In theAddress and currency>Currencysection, clickManage.

In theChange currencydialog, select your new billing currency.

ClickConfirm.


### Determining which billing charges are converted to your local currency

After local currency billing is activated for your store, all the bills that you receive from Shopify are issued in that currency. Some of the charges are converted from USD to your local currency, and others are issued at a set price in your local currency.


#### Charges without conversion fees

Shopify plan subscription charges are priced directly in your local currency and aren't converted from USD.


#### Charges with conversion fees

The following charges are issued in your local currency after they're converted from USD:

- App charges (one-time fees, usage fees, and subscription fees)
- Shopify POS subscriptions
- Theme purchases
- Domain purchases
- Shipping label purchases
- Third-party transaction fees

The conversion rates that Shopify applies to each charge are based on up-to-date currency exchange rates and include a 1.5% currency exchange fee, except for third-party transaction fees which are exempt. You can view the conversion rates for each charge on the bills in your Shopify admin.

### Managing payment methods for your Shopify bills

*Source: https://help.shopify.com/en/manual/your-account/manage-billing/paying-your-bills/managing-payments/managing-payment-methods*


## Managing payment methods for your Shopify bills

This page provides instructions on how to manage the payment methods that you use to pay the bills on your Shopify account. You can also add a backup payment method, and change your billing address.


### Add a payment method

If you didn't select a Shopify subscription plan and add a payment method when you first created your Shopify store, then you can add a new payment method with the following steps. Depending on your location, you might be able to add more than one payment method for your Shopify billing account.


##### Steps:

- From your Shopify admin, go toSettings>Billing.
- ClickBilling profile.
- ClickAdd payment method.
- Set up your payment method by doing either of the following:Follow the steps for setting up the payment method that's available to you.In thePayment method typedrop-down menu, select the payment method that you want to use, and then follow the steps for setting up and adding your payment method.

From your Shopify admin, go toSettings>Billing.

ClickBilling profile.

ClickAdd payment method.

Set up your payment method by doing either of the following:


### Update or change a card payment method

You can change your payment card or update your existing payment card's information at any time in your Shopify admin. Learn more aboutavailable payment methods.


##### Steps:

- From your Shopify admin, go toSettings>Billing.
- ClickBilling profile.
- In thePayment methodssection, click … >Replacefor the payment card that you want to update or change.
- In theReplace credit carddialog, enter the required information.
- ClickReplace credit card.

From your Shopify admin, go toSettings>Billing.

ClickBilling profile.

In thePayment methodssection, click … >Replacefor the payment card that you want to update or change.

In theReplace credit carddialog, enter the required information.

ClickReplace credit card.


### Adding a backup payment method

If you have multiple payment methods set up in your Shopify admin, then a backup payment method is automatically set for you. The backup payment method is used when your main payment method doesn't work.


#### Managing your primary and backup payment methods

If you have three or more payment methods set up in your Shopify admin, then you can choose which one to use as your main payment method and which one to use as a backup payment method. The following are examples of what you could do to manage your payment methods in your store'sBilling profile:

- Set a primary payment method: Click … >Make primaryto set a payment method as your new primary payment method.
- Remove a payment method: Click … >Deleteto remove any payment methods that you no longer want to use.
- Add a payment method: If it's available as an option, clickAdd payment methodto add a new payment method on your account.

If you have only two payment methods set up in your Shopify admin, then you can switch between them. When you switch your backup payment method to be the new primary payment method, the previous primary method automatically becomes your backup method.


#### Incompatibility considerations for backup payment methods

If you meet one or more of the following conditions, then you can't add a backup payment method. Review the following considerations:

- Your store is on the Plus plan.
- You make manual payments.
- You have only one other payment method, which is your Shopify Balance card.


### Delete an additional payment method

To delete a payment method, you need to have another payment method on file, such as a credit card or PayPal account. If you have only one payment method on file, then you can't delete it.


##### Steps:

- From your Shopify admin, go toSettings>Billing.
- ClickBilling profile.
- In thePayment methodssection, click … >Deletefor the payment method that you want to delete.
- ClickDelete.

From your Shopify admin, go toSettings>Billing.

ClickBilling profile.

In thePayment methodssection, click … >Deletefor the payment method that you want to delete.

ClickDelete.


### Change your billing address

If you change the address that's associated with your credit card or co-branded debit card, then update your billing information.


##### Steps:

- From your Shopify admin, go toSettings>Billing.
- ClickBilling profile.
- In thePayment methodssection, click…>Replacefor the credit card or co-branded debit card payment method that you want to change the billing address for.
- In theReplace credit carddialog, enter the required information, including your new billing address.
- ClickReplace credit card.

From your Shopify admin, go toSettings>Billing.

ClickBilling profile.

In thePayment methodssection, click…>Replacefor the credit card or co-branded debit card payment method that you want to change the billing address for.

In theReplace credit carddialog, enter the required information, including your new billing address.

ClickReplace credit card.

### Understanding Shopify's refund policy for plans

*Source: https://help.shopify.com/en/manual/your-account/manage-billing/refund-policy-subscriptions*


## Understanding Shopify's refund policy for plans

Shopify maintains a strict no-refund policy for Shopify plans as stated insection 5.10 of the Shopify Terms of Service. This applies universally across various circumstances includingplan cancellations and deactivations.


### Handling specific billing and refund scenarios

When dealing with plans on Shopify, you might encounter various scenarios where understanding the billing and refund policies is crucial. The following are some key situations and how to navigate them:

- Plan cancellation: If you cancel your Shopify plan, then no refunds are issued for any remaining period post-cancellation.
- Plan downgrades: Shopify plans are pre-paid. If you choose to downgrade mid-cycle, then your new plan will take effect at the end of your current billing cycle. Learn more aboutbilling cycles.
- Billing errors: In cases where you think there has been a billing error, you should contact Shopify Support. They will review your billing issue thoroughly and help you in resolving it.
- Unexpected charges: If you want to avoid unexpected charges, then you should cancel your plan before the next billing cycle starts. Familiarize yourself with theprocess of deactivating your store to prevent any unintended charges.
- Documentation for support: When reaching out to Shopify Support regarding a billing issue, have your account details, related billing statements, a description of the disputed transaction, and any pertinent documentation ready. This preparation helps streamline the support process.


### Handling unused service claims

Because Shopify plans are pre-paid, downgrading mid-cycle will result in your new plan becoming effective only at the end of your current billing cycle.


##### Note

Shopify doesn't provide refunds or offer refunds or credits for unused services.


### Request a refund for unauthorized or incorrect charges

For information about resolving unrecognized charges of billing discrepancies, or requesting a refund for unauthorized or incorrect charges, refer toResolving unknown charge issues on your Shopify bills.


### Refund eligibility in the event of a billing discrepancy

Shopify's Terms of Servicedon't allow for refunds. However, if there is a proven error, then you can discuss this with Shopify Support immediately to review and address the specific issue with your bill.


### Refunds for Shopify App Store purchases

For issues related to charges from apps bought through the Shopify App Store, these are managed directly with the app developer. Shopify does not handle refunds for these transactions, so you will need to contact the app developer directly to discuss any potential refunds.


### Requesting a refund or credit for Shopify App Store purchases

When seeking a refund orcredit for appsbought from the Shopify App Store, it's important to know the proper steps to engage with the app developer and understand the refund procedures.


#### How to request a refund or credit for Shopify App Store purchases

When you request a refund or credit for an app, the process can vary in the following ways depending on how the payment was handled:

- Payments processed by Shopify: If the charge for the app was processed through Shopify, then the app's developer can issue a refund or give you a credit. Credits are applicable to future purchases in the Shopify App Store and documented on your subscription bill.
- Payments processed externally: If the charge was processed outside Shopify, then the refund will be handled by the developer using the original payment method.

Always check the app's listing page or the developer's homepage for specific details on their refund policy as approval may depend on these terms.


##### Steps:

- Visit theShopify App Storeand search for the app.
- Click the app, and then clickGet support.
- Provide your information and a message regarding your request, and then clickSend message.

Replies from the developer will be sent to the email address associated with your Shopify account.


#### Uninstalling an app

If you decide you no longer need an app, then you canuninstall itdirectly from your Shopify admin.


### Refund policy for misspelled domains

Shopify doesn't issue refunds to merchants, including requests for refunds or credits for unused services, misspelled domains, or cases where merchants are ineligible for credits. For details on Shopify's refund policy, refer toSection 5.10 of the Shopify Terms of Service.


### Understanding transaction fee policies

When you cancel an order on Shopify, the transaction fee associated with that cancellation won't be refunded to your account nor credited back.

Transaction fees are separate from Shopify Payments fees, which are taken directly from your payout. Learn more aboutfees and costs.

## Managing stores and organizations

*Source: https://help.shopify.com/en/manual/your-account/manage-orgs-and-stores*


*This section contains 9 subsection(s)*

### Change or transfer ownership

*Source: https://help.shopify.com/en/manual/your-account/manage-orgs-and-stores/change-transfer-ownership*


## Change or transfer ownership


##### Plan requirement

If your store or organization is on the Shopify Plus plan, then you can create stores in your organization through your Shopify admin. For assistance with transferring or removing stores, or other complex store management tasks, contact Plus Support.

If your store or organization is on apricing planother than Shopify Plus, then you can change ownership of a store or organization that you own to a new owner in either of the following ways:

- For existing users: Change ownership to a user who already has access to your store through theSettings>Userspage
- For new owners: Transfer ownership to someone outside your store through theSettings>Generalpage

These steps work whether your store is part of an organization or not. If you're considering selling your store, then you can also find guidance onpreparing your store for sale.


### Considerations for changing ownership

Review the following considerations before you change ownership of a store or organization to an existing user:

- If your store or organization is on the Shopify Plus plan, then you can transfer stores through your Shopify admin. For assistance with complex store management tasks, you can contact Plus Support. Learn more aboutadding an existing store to your organization.
- The store owner has complete access to every part of the Shopify admin. If the store is part of an organization, then the organization owner also has complete access to the store, but cannot change store ownership unless they're also the store owner.
- An organization must have at least one store. If you have an organization with only one store, and remove that store from the organization, then the organization is deleted.
- A store can have only owner.
- Only the store owner can change or transfer ownership of a store.


### Changing ownership to an existing user

You can change the ownership of a store or an organization to an existing user within your store or organization.

If you want to change the ownership of your organization to someone without a user account in your organization, then you mustinvite themfirst.


##### Steps:

- From your Shopify admin, go toSettings>Users.
- Click the name of the current store owner. You must be the store owner.
- In theRolessection, click thebutton next to theStore ownerrole, and then clickView stores.
- In theView storesdialog, select the store that you want to change ownership of.
- In theStore ownersection, clickChange ownership.
- In the dialog, enter the new store owner's email address. The new store owner must be an existing user in theUserssection of your Shopify admin settings.
- ClickChange store ownership. You might need to re-authenticate depending on how recent your last login was. Follow the suggested verification method to verify your account.

From your Shopify admin, go toSettings>Users.

Click the name of the current store owner. You must be the store owner.

In theRolessection, click thebutton next to theStore ownerrole, and then clickView stores.

In theView storesdialog, select the store that you want to change ownership of.

In theStore ownersection, clickChange ownership.

In the dialog, enter the new store owner's email address. The new store owner must be an existing user in theUserssection of your Shopify admin settings.

ClickChange store ownership. You might need to re-authenticate depending on how recent your last login was. Follow the suggested verification method to verify your account.

- From your Shopify admin, go toSettings>Users.
- Click the name of the current organization owner. You must be the organization owner.
- In theOrganization ownersection, clickChange ownership.
- In the dialog, enter the new store owner's email address. The new organization owner must be an existing user in theUserssection of your Shopify admin settings.
- ClickChange organization ownership. You might need to re-authenticate depending on how recent your last login was. Follow the suggested verification method to verify your account.

From your Shopify admin, go toSettings>Users.

Click the name of the current organization owner. You must be the organization owner.

In theOrganization ownersection, clickChange ownership.

In the dialog, enter the new store owner's email address. The new organization owner must be an existing user in theUserssection of your Shopify admin settings.

ClickChange organization ownership. You might need to re-authenticate depending on how recent your last login was. Follow the suggested verification method to verify your account.


### Considerations for transferring ownership

Review the following considerations before you transfer ownership of a store to a new owner outside of your store or organization:

- If you decide to transfer a store outside of your organization, then you might want tosell your store.
- If you haven't met your billing threshold when you transfer ownership of a store to a new owner, then the new owner is responsible for paying any outstanding bills. Learn more aboutadditional preparations for transferring a store to a new owner.
- When you change ownership of a store in your organization, or group the store to another organization that you own, users keep their store permissions, but their organization permissions are removed. You or the new store owner might need to review staff permissions after you change the store's owner or organization.
- An organization must have at least one store. If you have an organization with only one store, and remove that store from the organization, then the organization is deleted.


### Preparations for transferring ownership


##### Note

This preparations list isn't exhaustive. There might be other considerations that apply to your store.

Before you transfer your store, review the following preparations:

- Ensure that your Shopify store is up-to-date, your store's inventory is accurate, and all store functions and operations are working as intended.
- If you have purchased a custom domain for your store, then you must transfer ownership of the domain to the new owner as well.
- Have abusiness valuationcompleted to calculate the fair market value of your business.
- Identify which business data and information you need to retain for your records after the sale. For example, save your bills byexporting your billing history. If you're using Shopify Payments, then considerexporting your payout history and transactions.
- Determine if any existing contracts or obligations will be impacted by the sale of your store to a new owner.If you're usingShopify CapitalorShopify Credit, then you will be unable to transfer your store.If you have an activeShopify Balance, then you must empty your Balance account and contact Shopify Support for further assistance with a store ownership transfer.
- Outline any requirements that must be maintained with the new ownership, such as employment contracts for current staff, existing brand assets or marketing guidelines, or existing contracts or professional relationships with third parties, such as fulfillment services or payment processors.
- If you haven't met your billing threshold when you transfer ownership of a store to a new owner, then the new owner is responsible for paying. You might want to factor this into your transition plan.
- Create a plan to transition your business to new ownership, including the timeline. Depending on the size and complexity of your business, onboarding a new owner to your brand and store processes can take days to months.
- If the business information connected to your Shopify Payments account needs to be updated as part of the transfer, then you'll need to contact Shopify Support.


### Selling your store


##### Tip

To learn more about selling your business, refer toHow To Sell Your Ecommerce BusinessandBusiness Valuation: How To Calculate the Value of Your Businesson the Shopify blog.

You can sell your Shopify store to another entrepreneur and earn money from the sale.

Shopify store owners must independently conduct all sales of their Shopify stores separately from the Shopify platform. If you don't have a buyer willing to take over ownership of your store, then you can post your store for sale on third-party online business marketplaces that broker the sales of ecommerce businesses between sellers and customers.

Business marketplaces include the following examples:

- Flippa
- Business Exits
- Acquire.com

Each third-party marketplace has different requirements and listing steps, and might include additional independent valuations of your business, legal resources, and brokers to help you find a buyer and complete the sale. Third-party marketplaces often charge additional fees for their services, which aren't set, controlled, or collected by Shopify.

After identifying a buyer, contact a legal professional for assistance with documentation relating to the sale of your store, including drafting a contract of sale with any requirements or agreements for both parties outlined.


### Checklist for preparing your store for a transfer


##### Note

Depending on the complexity of your business, there might be other steps required to completely transfer ownership that apply to your store.

Update the business contact information for your store in theGeneralsettings page of your Shopify admin, including the store email, store phone, and business address.

Update the store notification information to that of the new owner, such as theemail address for new order notifications.

Update the contact details for anycustom domainsyou've purchased for your store. If you've purchased a custom domain from Shopify, then follow the steps toedit your contact information.

Follow the steps toupdate your billing informationto the new owner's billing information. If you have any third-party apps that have your billing information outside of Shopify, then update your billing information to the new owner's billing information as well.

Update your store's payout information to the bank account of the new owner. Do this for all active payment methods your store supports.

- If you're using Shopify Payments, then follow the steps toedit the bank account informationon file. You also need toupdate your tax details.
- If you're using third-party payment providers (such as PayPal), then switch the account associated with the store to that of the new owner, or transfer ownership of the associated account to the new owner from within the payment provider platform.

Follow the steps to officiallytransfer ownershipof the store to the new owner. This removes account owner permissions from your Shopify login, so some parts of the store's Shopify admin (such as payment and billing information) will become restricted to you.


### Transfer ownership outside your store or organization

You can transfer a store to a new owner outside of your organization.

After you initiate the transfer, you can review the status of the transfer on theSettings>Generalpage of your Shopify admin.

To cancel the transfer, clickCancel transferin theStore transfersection. You can cancel the transfer only when the transfer is in progress.


##### Steps:

- From your Shopify admin, go toSettings>General.
- In theOrganizations and store transferssection, clickManage.
- SelectTransfer store to a new owner outside your business, and then clickContinue.
- You might need to re-authenticate to continue. ClickAuthenticateto follow the steps to authenticate your account.
- Enter the email address for the new owner.
- ClickTransfer.

From your Shopify admin, go toSettings>General.

In theOrganizations and store transferssection, clickManage.

SelectTransfer store to a new owner outside your business, and then clickContinue.

You might need to re-authenticate to continue. ClickAuthenticateto follow the steps to authenticate your account.

Enter the email address for the new owner.

ClickTransfer.

An email is sent to the new owner to accept the transfer. After they accept or decline, you receive an email indicating that they accepted or declined the store transfer.


### Accept ownership of a transfer

When ownership of a store or organization is transferred to you, you receive an email notification with a link to complete the transfer.

You can add the store directly to one of your existing organizations, create a new organization, or transfer the store without adding it to an organization.

If you skip the organization transfer, then store ownership is transferred to your account as a single store. You can still complete the steps to group the store to your organization at a later time.


##### Steps:

- From the store transfer email notification, clickGet started.
- Log in to your Shopify account.
- ClickAccept store.
- Accept store ownership transfer using one of the following options:

- To add the store to your existing organization, click the organization that you want to transfer a store to.
- To create a new organization and add a store to it, clickCreate new organization, enter a name, and then clickConfirm.
- To complete the transfer without adding the store to an organization, clickSkip this step.

### Managing names for your organization

*Source: https://help.shopify.com/en/manual/your-account/manage-orgs-and-stores/manage-org-settings*


## Managing names for your organization

TheSettings>Organizationsection of your Shopify admin displays your organization's name and a list of the stores in your organization. Each store in your organization displays the following information:

- The store name.
- A two-letter or three-letter store identifier and default icon or a custom icon.
- The store'smyshopify.comurl.


```
myshopify.com
```

You can perform the following actions from theOrganizationpage of your Shopify admin settings:

- Change your organization's name.
- Review and access the stores in your organization.
- Manage store identifiersfor the stores in your organization.
- Create a store. Learn more aboutmanaging stores in your organization.
- Search for and filter stores in your organization.

To manage details for stores in your organization, go to theSettings>Generalpage of your Shopify admin for that store. Learn more aboutmanaging store details.


### Update organization name

Only the organization owner can edit the organization name.


##### Steps:

- From your Shopify admin, go toSettings>Organization.
- Click theicon next to your organization name.
- Enter the new name.
- ClickSave.

From your Shopify admin, go toSettings>Organization.

Click theicon next to your organization name.

Enter the new name.

ClickSave.


### Store identifiers

Store identifiers include your store's internal name, initials, and icon. Identifiers are used by partners, users, and store staff to identify stores in your organization. Ensure that the store identifier is meaningful so that users can select stores easily.

The store initials are displayed as a two-letter or three-letter abbreviation in the global navigation menu. By default, the store initials are based on the first letters of a store's name. For example, a store with the nameSvenshirtshas the initials "Sve".

You can add the store's internal name and initials when youcreate a store, and update them as needed. The internal store name and initials don't affect what's displayed in your store or in any customer communications.


### Update internal store name and initials

If you change a store's internal name and initials, then they should be unique. Stores with identical names or initials make it difficult for users to identify stores.

Changing the internal store name fromOrganizationsettings doesn't change the store's name. To change the store's name,update the store detailsfrom theSettings>Generalpage of your Shopify admin.


##### Steps:

- From your Shopify admin, go toSettings>Organization.
- In theStoressection, click the icon of the store that you want to update.
- In the dialog, edit theStore namefield,Store initialsfield, or both.
- ClickSave.

From your Shopify admin, go toSettings>Organization.

In theStoressection, click the icon of the store that you want to update.

In the dialog, edit theStore namefield,Store initialsfield, or both.

ClickSave.

The sidebar menu of your Shopify admin displays the new internal name and initials.


### Update a store internal icon

If you change a store's internal icon, then the new icon should be unique. Stores with identical icons make it difficult for users to identify stores. To update the store icon, navigate to the admin of that store. The new internal icon displays in the store's admin and the store's listing in your organization.


##### Steps:

- From your Shopify admin, go toSettings>Organization.
- In theStoressection, click the store with the internal icon that you want to update.
- In the store's Shopify admin, clickSettings.
- Next to the store name, click the store icon.
- ClickUpload iconto upload a new icon for the store.
- ClickSave.

From your Shopify admin, go toSettings>Organization.

In theStoressection, click the store with the internal icon that you want to update.

In the store's Shopify admin, clickSettings.

Next to the store name, click the store icon.

ClickUpload iconto upload a new icon for the store.

ClickSave.

The sidebar menu of your Shopify admin displays the new internal icon.

### Managing stores in your organization

*Source: https://help.shopify.com/en/manual/your-account/manage-orgs-and-stores/manage-orgs*


*This section contains 4 subsection(s)*

### Creating stores

*Source: https://help.shopify.com/en/manual/your-account/manage-orgs-and-stores/manage-orgs/create-store*


## Creating stores


##### Plan requirement

If your store or organization is on the Shopify Plus plan, then you can create stores in your organization through your Shopify admin. For assistance with transferring or removing stores, or other complex store management tasks, contact Plus Support.

If your store or organization is on apricing planother than Shopify Plus, then can create a new store in your organization from theOrganizationpage of your Shopify admin settings.

If your organization is on the Shopify Plus plan, then refer toOverview of expansion stores on Shopify Plus plan organizationsfor steps on adding an expansion store to your organization.


#### User permission requirements

The following users can create stores in an organization:

- The organization owner.
- Users with theOrganization administratororganization role.
- Users with theStoresorganization permission.


### Create a new store


##### Note

You can change themyshopify.comURL that you select for your new store after it's created, but you can only change it one time.Learn more about choosing a new myshopify.com domain.


```
myshopify.com
```

To create a new store in an organization, you need to havethe required user permissions. When you create a store in an organization, you become the new store's owner. You can change the store owner after you create the new store.


##### Steps:

- From your Shopify admin, go toSettings>Organization.
- ClickCreate store.
- Fill out the set up form questions. You can also clickI don't want help setting upto skip this step.
- Select a plan, or clickSkip, I'll decide later.

From your Shopify admin, go toSettings>Organization.

ClickCreate store.

Fill out the set up form questions. You can also clickI don't want help setting upto skip this step.

Select a plan, or clickSkip, I'll decide later.

You can now log in to the store and start adding details.


### Configuring store-specific settings and information

To configure settings for a specific store, such as its payment providers or shipping settings,use that store's Shopify admin.

If your organization is on the Shopify Plus plan, then contact Shopify Plus Support to make any of the following changes:

- Change a store from development to production.
- Deactivate or close a store.
- Downgrade your store's Shopify subscription plan.


### Accessing a store

If you're the organization owner or a user with theOrganization administratorrole, and someone other than you creates a store in that organization, then you won't be able to access that store directly after it's created. In order to gain access to a specific store, you'll need to first go to theOrganizationpage of a store in the organization that you do have access to, and then select the new store.

After you have accessed the new store from your theOrganizationpage of your Shopify admin settings, you can access the store as usual.


##### Steps:

- Log into the Shopify admin of one of the stores in the organization that you already have access to.
- From your Shopify admin, go toSettings>Organization.
- In theStoressection, click the name of the store that you want to access.

### Group a store to an organization

*Source: https://help.shopify.com/en/manual/your-account/manage-orgs-and-stores/manage-orgs/group-store*


## Group a store to an organization


##### Plan requirement

Grouping a store to an organization is available only to stores and organizations on plans other than the Shopify Plus plan.

You can add an existing store to a new organization, or group a store to a different organization that you own. You can also group two stores to create a new organization. Grouping stores into organizations can let you manage multiple stores with shared users and centralized settings.

If you want to add a new store to an existing organization, thencreate a storeinstead.


### Eligibility requirements

All stores must meet the following requirements to group a store to an organization:

- Stores and organizations on the Shopify Plus plan can't group stores. Instead, reach out contact Shopify Plus Support.
- You must have at least two stores to group to create an organization.
- You must be the store owner of all stores that you want to group.
- You can't create an organization from stores that have INR billing currency.
- All stores within an organization must have the same billing currency. For example, you can create an organization with two stores that have USD billing currency. Any stores that have CAD billing currency won't be eligible to add to your organization.
- After the billing currency for the organization has been set, it can't be changed.


### Considerations

Review the following considerations for moving your store to a new owner or new organization:


#### User permission considerations

- When grouping a store in your organization to a new owner or another organization you own, users keep their store permissions, but their organization permissions are removed. You or the new store owner might need to review staff permissions after you complete a grouping.
- After you create a new organization, users who were assigned user management or billing might have their permissions removed because these are now organization permissions. Review user permissions to ensure they're assigned the correct roles after you've created your new organization.


#### Billing organization permission and Finance store permission considerations

- After you group a store in an organization, the followingFinancestore permissionsare moved to theBillingorganization permissions, and are removed from all users except for the organization owner:View billing and receive billing emailsEdit billing payment methods and pay invoices
- Billingorganization permissions apply to all stores in an organization. Because this is sensitive information,Billingpermissions are only available to the organization owner, and to any staff with theOrganization administratorrole.
- You can still assign the followingFinancestore permissionsto store roles in your organization:Manage planManage app billingView Shopify Payments payoutsManage other payment settingsView Balance account activityView all Shopify Credit account activity


#### Additional considerations

- Only the organization owner can create an organization and group stores in an organization.
- If you transfer a store to a new owner or remove a store from the organization, and it's the only store in your organization, then the organization is deleted.


### Group stores

You can group a store to a different organization that you own, or group the stores to a new an organization.


##### Steps:

- From your Shopify admin, go toSettings>General.
- In theOrganizations and store transferssection, clickManage.
- In theGroup or transfer storedialog, clickGroup store in an organization, and then clickContinue.
- In theGroup store in an organizationsection, choose one of the following options:

From your Shopify admin, go toSettings>General.

In theOrganizations and store transferssection, clickManage.

In theGroup or transfer storedialog, clickGroup store in an organization, and then clickContinue.

In theGroup store in an organizationsection, choose one of the following options:

- To group the store into an eligible organization, select the organization that you want to add or transfer a store to.
- To group the store into a new organization, clickCreate organization, and then give your organization a new name.

- ClickContinue.
- Review the organization details, and then clickConfirm.

After you create an organization, you can add or remove stores from your organization, or group additional stores to your new organization.

### Remove a store from an organization

*Source: https://help.shopify.com/en/manual/your-account/manage-orgs-and-stores/manage-orgs/remove-store*


## Remove a store from an organization


##### Plan requirement

If your store or organization is on the Shopify Plus plan, then you can create stores in your organization through your Shopify admin. For assistance with transferring or removing stores, or other complex store management tasks, contact Plus Support.

If your store or organization is on apricing planother than Shopify Plus, then you can remove a store from an organization from theSettings>Generalpage of your Shopify admin. If you want to move the store to a different organization, then you cangroup the storeto a different organization ortransfer the storeto a new owner instead.


#### Considerations

Before you remove a store from your organization, review the following considerations:

- After you remove a store from an organization, the billing payment method is removed. Update your billing payment method to ensure your store's billing isn't interrupted.
- Organization roles aren't retained if a store is no longer part of an organization. The organization owner can set these roles up again in the store after it's removed from the organization.
- As an organization owner, you can have stores owned by other users in your organization. When you remove a store from an organization, the store owner remains the same as it was in the organization. If you prefer to be the store owner, then you need to change ownership of the store owner to your account.
- If the store you remove is the only store in the organization, then the organization is deleted.


#### User permission requirements

The following users can remove stores from an organization:

- The organization owner.
- Users with theOrganization administratororganization role.
- Users with theStoresorganization permission.


### Remove a store from an organization

To remove a store from an organization, you need to havethe required user permissions.


##### Steps:

- From your Shopify admin, go toSettings>General.
- ClickRemove store from organization.
- ClickRemove store.
- Optional: To add a billing payment method, go toSettings>Billing.
- In theCurrent billing cyclesection, clickEdit billing profile.
- In thePayment methodssection, clickAdd payment method.
- Choose yourPayment method type. Depending on the payment method, add required information or log in to PayPal and add the payment method.

From your Shopify admin, go toSettings>General.

ClickRemove store from organization.

ClickRemove store.

Optional: To add a billing payment method, go toSettings>Billing.

In theCurrent billing cyclesection, clickEdit billing profile.

In thePayment methodssection, clickAdd payment method.

Choose yourPayment method type. Depending on the payment method, add required information or log in to PayPal and add the payment method.

### Viewing stores

*Source: https://help.shopify.com/en/manual/your-account/manage-orgs-and-stores/manage-orgs/view-filter-stores*


## Viewing stores

You can view and filter a list of the stores in your organization. The store list includes the following information:

- The store name.
- A two-letter or three-letter store identifier and default icon or a custom icon.
- The store'smyshopify.comurl.


```
myshopify.com
```

If your store is on the Shopify Plus plan, then the following information is also included:

- Storestatus.
- Storetype.


### Store status


##### Plan requirement

Store status is available only for organizations on the Shopify Plus plan.

A store's status is either active or pending Shopify Plus contract addition. By default, only active stores are displayed in theStoressection of theOrganizationsettings. To review pending stores, clickPending.

Active stores are fully activated stores.

An active store isn't necessarily open to the public. Some setup for a new store might be required, such as adding products, staff, or sales channels.

Pending stores arenewly created stores that might exceed your contract limits.

Pending stores become active after the request has been processed by Shopify and you've approved any additional charges.


### Store type

A store's type is its general purpose. The type might affect the billing or setup of the store, but won't restrict its features or capabilities. This feature is only available on the Shopify Plus plan.

### Managing pricing plans

*Source: https://help.shopify.com/en/manual/your-account/manage-orgs-and-stores/manage-pricing-plan*


*This section contains 3 subsection(s)*

### Managing store details

*Source: https://help.shopify.com/en/manual/your-account/manage-orgs-and-stores/manage-store-details*


## Managing store details

From theSettings>Generalpage of your Shopify admin, you can edit and update details about your store, such as the store name and address.

TheGeneralpage of your Shopify admin settings has the following sections:

- Store details: Manage yourstore details, such as store name, phone number, and email address in this section.
- Business details: Review your store details, such as store name, phone number, and email address in this section. If your store is part of an organization and on the Shopify Plus plan, then you canswitch your store's default business entity.
- Store defaults: Manage your defaultcurrency,currency formatting,measurement and weight units, andtime zonein this section.
- Order ID: Format yourorder IDsin this section.
- Order processing: Manageorder processingsettings in this section.
- Brand assets: Managebrandingfor your store in this section.
- Resources: Accessadditional Shopify resources, such as theShopify changelog, keyboard shortcuts for navigating the admin, and thestore activity login this section.
- Organizations and store transfers: Change who owns your store bytransferring ownershipto a new owner (whether they're part of your organization or not), orgroup your store into an organizationin this section.

To change your Shopify account details, refer toManaging your Shopify account.


### Manage store details

You can update your store's name, email address, and phone number. The email address that you provide is the email address that customers can use to contact you. You must provide an email address in theStore detailssection.

You can also choose to add a phone number with customers to provide additionalcustomer service. This setting is optional.

Changing your store name doesn't change your defaultmyshopify.comdomain name. Learn more aboutchoosing a newmyshopify.comdomain name.


```
myshopify.com
```


```
myshopify.com
```


##### Steps:

- From your Shopify admin, go toSettings>General.
- In theStore detailssection, click theicon next to the store name.
- In theEdit profiledialog, underStore name, edit the store name, email address, or add or edit a store phone number.
- ClickSave.

From your Shopify admin, go toSettings>General.

In theStore detailssection, click theicon next to the store name.

In theEdit profiledialog, underStore name, edit the store name, email address, or add or edit a store phone number.

ClickSave.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapGeneral.
- In theStore detailssection, tap theicon next to the store name.
- In theEdit profiledialog, underStore name, edit the store name, email address, or add or edit a store phone number.
- TapSave.

From theShopify app, tap>Settings.

In theStore settingssection, tapGeneral.

In theStore detailssection, tap theicon next to the store name.

In theEdit profiledialog, underStore name, edit the store name, email address, or add or edit a store phone number.

TapSave.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapGeneral.
- In theStore detailssection, tap theicon next to the store name.
- In theEdit profiledialog, underStore name, edit the store name, email address, or add or edit a store phone number.
- Tap✓.

From theShopify app, tap>Settings.

In theStore settingssection, tapGeneral.

In theStore detailssection, tap theicon next to the store name.

In theEdit profiledialog, underStore name, edit the store name, email address, or add or edit a store phone number.

Tap✓.


### Change your store address

The address of your store is used to determine your store's location. Changing your store's country might affect the following details:

- Your subscription fees and billing currency.
- The local language and currency for your store.
- Your tax and duty obligations.
- Shipping availability.
- Your access to Shopify products and services.

TheShopify Terms of Servicerequire you to maintain an accurate location based on your current jurisdiction.

Your legal name and business address displays on your bill. With the correct name and address listed on your Shopify bill, you might be able to claim Shopify as a business expense.

If your store usesShopify Payments, then you need to deactivate Shopify Payments before you can change your store's country in your Shopify admin.


##### Steps:

- From your Shopify admin, go toSettings>General.
- In theStore detailssection, click theicon next toBilling address.
- Enter your legal business name and business address, and then clickSave.

From your Shopify admin, go toSettings>General.

In theStore detailssection, click theicon next toBilling address.

Enter your legal business name and business address, and then clickSave.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapGeneral.
- In theStore detailssection, tap theicon next toBilling address.
- Enter your legal business name and business address.
- TapSave.

From theShopify app, tap>Settings.

In theStore settingssection, tapGeneral.

In theStore detailssection, tap theicon next toBilling address.

Enter your legal business name and business address.

TapSave.

- From theShopify app, tap>Settings.
- In theStore settingssection, tapGeneral.
- In theStore detailssection, tap theicon next toBilling address.
- Enter your legal business name and business address.
- Tap✓.

From theShopify app, tap>Settings.

In theStore settingssection, tapGeneral.

In theStore detailssection, tap theicon next toBilling address.

Enter your legal business name and business address.

Tap✓.

## Deactivating your store

*Source: https://help.shopify.com/en/manual/your-account/pause-deactivate-store*


## Deactivating your store

If you're thestore ownerand your store is eligible, then you can cancel your subscription, and your store automatically deactivates at the end of your current billing cycle.


##### Note

To deactivate a store that's on the Shopify Plus plan, contact Shopify Plus Support.

You can alsotake a pause from selling on Shopify temporarilyinstead without deactivating your store.

If you want to deactivate your store, but can't remember your email or password, then you canrecover your Shopify login details.


##### Caution

Before you deactivate your store, make sure that you review and understand theterms of service.


##### Tip

To see more videos, visit ourYouTube channel.


### Considerations before deactivating your store

Before you deactivate your store, review some considerations for how to prevent potential issues regarding closing your store.


##### Note

The list below isn't exhaustive. There might be other considerations that apply to your store.

Consider what store information and assets you want to retain:

- You can't create a new online store that uses the samemyshopify.comdomain. You can create a new store that is branded with the same name, but yourmyshopify.comdomain is unique to each store. For example, you deactivate a store that you namedVery Good Thingsand that had the URLvery-good-things.myshopify.com. If you decide to create a new store, then you can still name itVery Good Things, but you can't use the URLvery-good-things.myshopify.com.
- Save your store information byexporting CSV files.
- If you've purchased a theme, then considerdownloading  a backup of your theme. Themes are licensed only to the store you originally buy it for, but you can also contact Shopify Support to have the license transferred to another Shopify store you own.


```
myshopify.com
```


```
myshopify.com
```


```
Very Good Things
```


```
very-good-things.myshopify.com
```


```
Very Good Things
```


```
very-good-things.myshopify.com
```

Consider how your financial obligations will resolve:

- For more information about dealing with pending Shopify Payments payouts, outstanding third-party fees and charges, and other financial matters, refer toUnderstanding billing implications before pausing or deactivating your Shopify store.

Consider how your existing customers with unfulfilled orders might be impacted:

- If you sell gift cards, then you might need to resolve outstanding cards. You canexportyour store's gift card CSV file that contains the information that you need to resolve any outstanding cards.
- If you sell products with differentpurchase options(such as subscriptions or preorders), then you might need to resolve outstanding orders. Learn more aboutissuing refunds.
- Chargebackscan still be issued by a cardholder even if the store has been deactivated. Deactivating your store means you won't be able to submit additional evidence through the Shopify admin in the event of a chargeback.

Consider how yourcustom domainmight be impacted:

- If you have a custom domain that you bought through Shopify, then you cantransfer it to a third-party domain provider.
- If you have a custom domain that you bought through a third-party, then you canremove it from your storeusing your Shopify admin. If you don't remove your domain from your Shopify store before deactivating it, then you might not be able to use it for another website.
- Make sure todeactivate automatic renewalfor your custom domain on your registrar's website to avoid unexpected charges.
- If you plan to deactivate your store and transfer your domain to a new platform, then be aware that Shopify'sHTTP Strict Transport Security (HSTS)policy remains in effect on your domain for 90 days after you deactivate your store. This policy helps to ensure the safety of the information about your business and your customers.If you transfer your domain to another platform that uses HTTPS, then you don't need to take any additional steps.If you transfer your domain to a platform that doesn't use HTTPS, then for the next 90 days, an error message is displayed in the browser when anyone attempts to visit your domain. The error message might state that the site isn't trusted or that the certificate isn't valid. Wait until the 90-day period is over, or consider transferring your domain to a platform that supports HTTPS.


### Cancel your subscription and deactivate your Shopify store

You can deactivate your Shopify store at any time. To deactivate a store that's on the Shopify Plus plan, contact Shopify Plus Support.

After your store automatically deactivates at the end of your current billing cycle, your Shopify subscription is canceled and you can't access your Shopify admin. If you want to log back in to your store, then you need to enter a valid payment method toreactivate your store.


##### Note

For security reasons, Shopify Support can't deactivate your store for you. You need to deactivate the store yourself.


##### Steps:

- From your Shopify admin, go toSettings>Plan.
- Do one of the following:

From your Shopify admin, go toSettings>Plan.

Do one of the following:

- If your store is in the free trial period, then clickCancel trial.
- If your store is on a paid plan, then clickCancel plan.

- If applicable, then review the options to switch to thePause and buildplan, or start a new store.
- If you still want to deactivate, then clickCancel plan.
- Select a reason for the deactivation.
- Optional: If available, then add a comment to explain further.
- ClickContinue.
- Enter your password, and then do one of the following:

- If your store is in the free trial period, then clickCancel trial.
- If your store is on a paid plan, then clickCancel plan.

- Log in to theShopify appas thestore owner.
- Tap…>Settings.
- TapPlan.
- Do one of the following:

- If your store is in the free trial period, then tapCancel trial.
- If your store is on a paid plan, then tapCancel plan.

- Select a reason for the deactivation.
- Optional: If available, then add a comment to explain further.
- TapSave.
- Enter your password, and then tapSave.

- Log in to theShopify appas thestore owner.
- Tap☰>Settings.
- TapPlan.
- Do one of the following:

- If your store is in the free trial period, then tapCancel trial.
- If your store is on a paid plan, then tapCancel plan.

- Select a reason for the deactivation.
- Optional: If available, then add a comment to explain further.
- Tap✓.
- Enter your password, and then Tap✓.

You'll receive an email to confirm that your store's deactivated. You can still re-open your store or view your past bills. Your store's information is guaranteed for 2 years. If you reactivate your store within the 2 year time frame, then you can re-open the store without rebuilding.

You can also re-open your store andpause your plan.


### Delete your data

Your store's information is guaranteed for 2 years, in case you decide to re-open your store. However, you can request that the personal information about your store's customers be deleted before that timeframe.

Learn more aboutdeleting your data.


### Reactivate your store

If you deactivated your store and haven't reached the end of your current billing cycle, then you canreactivate your plan. If you decide to reactivate your store, then you can log back in and select a new plan.


##### Steps:

- Log in to your store as thestore owner.
- ClickRe-open<shop-name>.myshopify.com.
- Review the available plans, and then select a plan from the plan page.
- Enter your payment information in theReview and Subscribesection.
- ClickSubscribeto reactivate your store.


```
<shop-name>
```

## Resolving unauthorized use of your email on Shopify

*Source: https://help.shopify.com/en/manual/your-account/resolving-unauth-use-of-email*


## Resolving unauthorized use of your email on Shopify

If you suspect that your email has been used without your consent to open a Shopify store, then you can refer to the steps on this page to regain control of your information and close the account.

For detailed guidance on reporting issues with a Shopify store or merchant, including problems with orders, intellectual property infringement, or violations ofShopify's Acceptable Use Policy, refer toReport an issue with a Shopify store or merchant.


### Self-service resolution

Having your email associated with a Shopify store without your consent requires reclaiming access to the account and then shutting it down. This will only take a few steps to complete.


##### Steps:

- Use thereset your passwordoption to regain control of any account(s) opened using your email.
- After you have reset your password,log in to the Shopify account.
- After logging in, follow the steps todeactivate the unauthorized store.


#### What happens after deactivation?

After you deactivate the Shopify store, it will become inactive and inaccessible, effectively closing all operations and transactions on the account. If you have any concerns that additional personal information was submitted in the creation of the unauthorized account, then you could also submit adata erasure request.


### Handling two-step authentication (2FA) on the account

After resetting the password and attempting to log in, you might encounter a two-step authentication (2FA) process that you cannot complete, particularly if these extra security measures were not initially configured by you.

In these scenarios, you need to reset your password and complete the login issue form. A member of the Account Security team will verify your identity and review your request to remove the existing security feature.


##### Steps:

- Reset your password.
- Complete thelogin issue formto submit a ticket for 2FA removal. You will need to provide an explanation of your issue in the message field before submitting.
- The issue will be escalated to the Account Security team to verify your request, and a team member will contact you with further instructions.


### Dealing with accounts marked as inactive

If your login attempt indicates that the account is inactive and access is restricted, then no further action is required to close the account as it’s already considered deactivated.


### Requesting email erasure

If you want to have your email removed from the unauthorized account, then you cansubmit a data erasure request. This allows you to request that your email be erased from the account directly.

## Managing users

*Source: https://help.shopify.com/en/manual/your-account/users*


*This section contains 11 subsection(s)*

### Exporting your user management information as a CSV file

*Source: https://help.shopify.com/en/manual/your-account/users/csv-exports*


## Exporting your user management information as a CSV file

You can export your list of users, roles, groups, and user activity logs as a CSV file. Exporting user management data can help you maintain records, conduct security audits, and track account activity across your organization. Exporting this information about your organization can be a requirement when performing internal or security audits.

You can export your user management data at any time from your Shopify admin. Links to the CSV files are sent to your email address, and you must log in to your Shopify account to download the files. For security purposes, you must be theorganization owneror anorganization administratorto access the exported CSV files.

Links to download the CSV files expire after 7 days.


### Export your user list as a CSV file

You can export your list of users as a CSV file. Links to CSV files are sent to your email address, and you must be logged in to your Shopify account to download the files.

The user CSV file contains the following information about each of your users:


```
TRUE
```


```
FALSE
```

Users that are assigned multiple roles or multiple stores display in multiple rows in the CSV export, with 1 row per role and store assignment. Fields without applicable information are left blank, such as when a user doesn't have an assigned role or group.


##### Steps:

- From your Shopify admin, go toSettings>Users.
- ClickExport.
- In theExport usersdialog, clickExport.

From your Shopify admin, go toSettings>Users.

ClickExport.

In theExport usersdialog, clickExport.

When the CSV arrives in your email inbox, clickDownload fileto download the CSV file to your device. The option to download the file expires after 7 days.


### Export your roles list as a CSV file

You can export your list of roles as a CSV file. Links to CSV files are sent to your email address, and you must be logged in to your Shopify account to download the files.

The roles CSV file contains the following information about each of your roles:

- If the value is empty, then manager approval isn't required.
- If the value isTRUE, then manager approval is enforced.


```
TRUE
```

Roles with multiple permissions display in multiple rows in the CSV export, with 1 row per permission or app. Fields without applicable information are left blank.


##### Steps:

- From your Shopify admin, go toSettings>Users.
- ClickRoles.
- ClickExport.
- In theExport rolesdialog, clickExport.

From your Shopify admin, go toSettings>Users.

ClickRoles.

ClickExport.

In theExport rolesdialog, clickExport.

When the CSV arrives in your email inbox, clickDownload fileto download the CSV file to your device. The option to download the file expires after 7 days.


### Export your groups as a CSV file


##### Plan requirement

Exporting groups is available only to stores on Shopify Plus.

You can export your list of groups as a CSV file. Links to CSV files are sent to your email address, and you must be logged in to your Shopify account to download the files.

The group CSV file contains the following information about each of your groups:

Groups assigned to multiple roles or stores display in multiple rows in the CSV export, with 1 row per role and store assignment.


##### Steps:

- From your Shopify admin, go toSettings>Users.
- ClickGroups.
- ClickExport.
- In theExport groupsdialog, clickExport.

From your Shopify admin, go toSettings>Users.

ClickGroups.

ClickExport.

In theExport groupsdialog, clickExport.

When the CSV arrives in your email inbox, clickDownload fileto download the CSV file to your device. The option to download the file expires after 7 days.


### Export your user activity logs as a CSV file

You can export your user activity logs as a CSV file. Links to CSV files are sent to your email address, and you must be logged in to your Shopify account to download the files.


##### Note

The user activity log CSV contains up to the last 6 months of data. Events that occurred over 6 months ago from the time of the export aren't included in the CSV file.

The user activity log CSV file contains the following information about each of your events:


##### Steps:

- From your Shopify admin, go toSettings>Users.
- ClickSecurity, and then in theUser activity logssection, clickView.
- ClickExport.
- In theExport activity logsdialog, clickExport.

From your Shopify admin, go toSettings>Users.

ClickSecurity, and then in theUser activity logssection, clickView.

ClickExport.

In theExport activity logsdialog, clickExport.

User activity log exports can take awhile. When the CSV arrives in your email inbox, clickDownload fileto download the CSV file to your device. The option to download the file expires after 7 days.

### Groups

*Source: https://help.shopify.com/en/manual/your-account/users/groups*


## Groups


##### Plan requirement

Groups are available only for organizations on the Shopify Plus plan.

A user group is a collection of users that share certainroles. For example, you can add aNorth American Customer Supportgroup for customer support users, or aB2B Sales Teamgroup for users who manage B2B related tasks. When you assign a user to a group, they're automatically assigned to any roles that are assigned to the group. A user can be added to multiple groups.

When a user is removed from a user group, the roles assigned from the user group are removed. After a group is deleted, all of the roles and stores assigned with the group are removed from any users that were assigned to that group.


### Create a group

- From your Shopify admin, go toSettings>Users.
- ClickGroups.
- ClickAdd group.
- Enter a name and a description for the group.
- ClickAssign.
- Select a role that you want to assign to the group. If you're adding a store role, then select the store that you want to assign to the group. Repeat for as many roles as you want to assign to the group.
- ClickSave.

From your Shopify admin, go toSettings>Users.

ClickGroups.

ClickAdd group.

Enter a name and a description for the group.

ClickAssign.

Select a role that you want to assign to the group. If you're adding a store role, then select the store that you want to assign to the group. Repeat for as many roles as you want to assign to the group.

ClickSave.


### Assign a new role to a group

- From your Shopify admin, go toSettings>Users.
- ClickGroups.
- Click the group that you want to assign to a new role.
- ClickAssign.
- Select a role that you want to assign to the group. If you're adding a store role, then select the store that you want to assign to the group. Repeat for as many roles as you want to assign to the group.
- Optional: If you need to remove a role from the user group, then click…>Remove rolenext to the role that you want to remove.
- ClickSave.

From your Shopify admin, go toSettings>Users.

ClickGroups.

Click the group that you want to assign to a new role.

ClickAssign.

Select a role that you want to assign to the group. If you're adding a store role, then select the store that you want to assign to the group. Repeat for as many roles as you want to assign to the group.

Optional: If you need to remove a role from the user group, then click…>Remove rolenext to the role that you want to remove.

ClickSave.


### Duplicate a group

You can duplicate the roles and store assignments for an existing group.


##### Steps:

- From your Shopify admin, go toSettings>Users.
- ClickGroups.
- Click the group that you want to duplicate.
- ClickActions>Duplicate.
- In theNamesection, enter a new name for the duplicated group.
- Optional: Make any of the following changes:In theDescriptionsection, enter a description for the duplicate group.In theRolessection, assign or remove roles, or edit store access for assigned roles.
- ClickSave.

From your Shopify admin, go toSettings>Users.

ClickGroups.

Click the group that you want to duplicate.

ClickActions>Duplicate.

In theNamesection, enter a new name for the duplicated group.

Optional: Make any of the following changes:

ClickSave.


### Delete a group

- From your Shopify admin, go toSettings>Users.
- ClickGroups.
- Click the group that you want to delete.
- ClickActions>Delete.
- ClickDeleteto confirm.

From your Shopify admin, go toSettings>Users.

ClickGroups.

Click the group that you want to delete.

ClickActions>Delete.

ClickDeleteto confirm.


### Assign a group to a user

- From your Shopify admin, go toSettings>Users.
- Click the user that you want to add to the group.
- ClickAssign.
- Select the group that you want to assign to the user.
- ClickSave.

From your Shopify admin, go toSettings>Users.

Click the user that you want to add to the group.

ClickAssign.

Select the group that you want to assign to the user.

ClickSave.


### Assign a group to users in bulk

- From your Shopify admin, go toSettings>Users.
- In theUserslist, select the checkboxes for the staff that you want to assign a role to.
- ClickAssign user group.
- Select a role from the drop-down menu, and then clickDone.

From your Shopify admin, go toSettings>Users.

In theUserslist, select the checkboxes for the staff that you want to assign a role to.

ClickAssign user group.

Select a role from the drop-down menu, and then clickDone.


### Remove a group from a user

- From your Shopify admin, go toSettings>Users.
- Click the user that you want to remove from the group.
- Click theicon next to the group that you want to remove the user from, and then clickRemove group.
- ClickSave.

From your Shopify admin, go toSettings>Users.

Click the user that you want to remove from the group.

Click theicon next to the group that you want to remove the user from, and then clickRemove group.

ClickSave.

### Inviting users

*Source: https://help.shopify.com/en/manual/your-account/users/invite-users*


## Inviting users


##### Plan requirement

Store and organizations on the Shopify Plus plan can also set up System for Cross-domain Identity Management (SCIM) to create and manage users. Learn more aboutcreating users with SCIM.

You can invite staff members to your store or organization by creating users in your Shopify admin and assign them roles to limit their access to parts of your store or organization. Learn more aboutroles, and the availablepermissionsfor different role categories.

If you have Shopify POS, then you can also set up POS only staff who don't have access to your Shopify admin. Learn more aboutadding POS staff.

The number of users that you can add depends on your plan. Learn more about themaximum number of users for each plan.

If you want to invite a collaborator, then refer toCollaborator accounts.


### User permission requirements

The following users can manage users in the Shopify admin:

- For single stores not on the Shopify Plus plan, the following types of users can manage users:Thestore owner.Users with theAdministratorstore role.
- For organizations, or for a store on the Shopify Plus plan, the following types of users can view and grant access requests:Theorganization owner.The store owner.Users with theOrganization administratororganization role.Users with theStore user administratororganization role.


##### Plan requirement

This feature is available only for locations that are currently on theShopify POS Pro subscription.

The following types of users can manage POS staff from the Point of Sale channel or from Shopify POS:

- The store owner.
- The organization owner.
- POS staff with theManage Point of Sale staffPOS permission.


### Inviting Shopify admin users


##### Note

If your store is on the Basic or Starter plans, then you can't add users. Review themaximum users for each plan.

After you invite a user, the staff member receives an email invitation to complete the set up of their user account. Invitations to create a staff login expire in seven days. If the invitation isn't accepted within seven days, thenremoveand re-add the user to send a new invitation.

Users who haven't completed their accounts have thePendingstatus in theSettings>Userssection of your Shopify admin.


##### Steps:

- From your Shopify admin, go toSettings>Users.
- ClickAdd users.
- Enter the email address of the user. This email is where they'll receive the invitation as well as any email notifications relating to your store.
- In theRolessection, select at least one role to assign to the user.
- Optional: In thePermissions summarysection, review the permissions for all assigned roles. If there are permissions that you don't want to include, then you canedit a role or create a new role.
- In theTwo-step authenticationsection, select whether two-step authentication is required or not when the user logs in through a browser.
- ClickSave.

From your Shopify admin, go toSettings>Users.

ClickAdd users.

Enter the email address of the user. This email is where they'll receive the invitation as well as any email notifications relating to your store.

In theRolessection, select at least one role to assign to the user.

Optional: In thePermissions summarysection, review the permissions for all assigned roles. If there are permissions that you don't want to include, then you canedit a role or create a new role.

In theTwo-step authenticationsection, select whether two-step authentication is required or not when the user logs in through a browser.

ClickSave.


### Accepting an invitation

If you receive an invitation to join a Shopify store or organization, then you have seven days to accept the invitation.


##### Steps:

- From the invitation email, clickAccept invite.
- Log in to your Shopify account.
- Optional: If you don't have a Shopify account, then create aShopify account, enter the following information:Email addressFirst name and last nameOptional: Phone numberPassword
- Click the name of the store that you're invited to join.

After seven days the link will expire. If the link in your invitation email no longer functions, then you need a new invitation. Contact the administrator that sent you the invitation to request a new one.

### Managing users

*Source: https://help.shopify.com/en/manual/your-account/users/manage-users*


## Managing users

Eligible userscan manage users from theSettings>Userspage of your Shopify admin.


### Considerations for managing users

Review the following considerations for managing users in your Shopify admin.


#### Role category and user type availability requirements

You can create the following types of users and assign different roles depending on your pricing plan:

- Stores and organizations on all plans other than the Basic or Starter plans can add users to the Shopify admin and assign store roles to users.All organizations can assign roles managed by Shopify to Shopify admin users.Stores and organization on the Shopify Plus plan can assign custom organization roles to Shopify admin users.


#### User and staff management permission requirements

The following users can manage roles:

- For single stores not on the Shopify Plus plan, the following types of users can manage roles:Thestore owner.Users with theAdministratorstore role.
- For stores on the Shopify Plus plan and for organizations, users exist at the organization level. The store owner in an organization can't create or manage roles. the following types of users can manage roles:Theorganization owner.The store owner.Users with theOrganization administrator roleorganization role.Users with theStore user administrator roleorganization role


#### Assign a role to a user

You can assign one or more roles to a user. If a user has more than one role assigned, then that user is granted the cumulative permissions from all the user's assigned roles.


##### Steps:

- From your Shopify admin, go toSettings>Users.
- In theUserslist, select the user that you want to assign a role to.
- In theRolessection, clickAssign.
- In theRoles and groupssection, click>Edit store access, and then select the stores that you want the user to have access to.
- ClickSave.

From your Shopify admin, go toSettings>Users.

In theUserslist, select the user that you want to assign a role to.

In theRolessection, clickAssign.

In theRoles and groupssection, click>Edit store access, and then select the stores that you want the user to have access to.

ClickSave.


#### Assign a role to users in bulk

You can assign roles to users in bulk.


##### Steps:

- From your Shopify admin, go toSettings>Users.
- In theUserslist, select the checkboxes for the staff that you want to assign a role to.
- ClickAssign role.
- Select a role from the drop-down menu, and then clickContinue.
- Select the stores that you want the user to have access to.
- ClickDone.

From your Shopify admin, go toSettings>Users.

In theUserslist, select the checkboxes for the staff that you want to assign a role to.

ClickAssign role.

Select a role from the drop-down menu, and then clickContinue.

Select the stores that you want the user to have access to.

ClickDone.


#### Remove a role from a user

You can remove a role from a user. Removing a role removes all related permissions for that role.


##### Steps:

- From your Shopify admin, go toSettings>Users.
- In theUserslist, select the user that you want to remove a role from.
- In theRoles and groupssection, click>Remove rolefor the role that you want to remove.
- ClickSave.

From your Shopify admin, go toSettings>Users.

In theUserslist, select the user that you want to remove a role from.

In theRoles and groupssection, click>Remove rolefor the role that you want to remove.

ClickSave.


#### Deactivate or reactivate a user

You can deactivate a user so that the user can't log in to your store any more. For security purposes, deactivate any unused user logins. If you deactivate a user who is aShopify Credit secondary cardholderwith active cards, then theircards are automatically lockedand can't be used.


##### Steps:

- From your Shopify admin, go toSettings>Users.
- Click the user's name.
- ClickSuspend access.
- ClickSuspend.

From your Shopify admin, go toSettings>Users.

Click the user's name.

ClickSuspend access.

ClickSuspend.

You can reactivate the user at anytime by clickingReactivate. If you reactivate a user who is aShopify Credit secondary cardholderwith active cards, then their cards are automatically unlocked.


#### Remove a user from your store

If one or more users share the account that you want to delete, then create a separate user for your active user first.

If you remove a user who is aShopify Credit secondary cardholderwith active cards, then their cards are automatically canceled and can't be used.


##### Steps:

- From your Shopify admin, go toSettings>Users.
- Click the user's name.
- To permanently remove the user from your store, clickRemoveuser name.
- Enter the password for the account that you're signed into, and then clickRemove.

From your Shopify admin, go toSettings>Users.

Click the user's name.

To permanently remove the user from your store, clickRemoveuser name.

Enter the password for the account that you're signed into, and then clickRemove.

The user is removed permanently from your store, and is no longer available from your Shopify admin. You can't undo this action.


#### Revoke device permissions

If an existing user uses a device or an application to access your Shopify store, but lose the device, then you can log the user out and require them to log in again. This can help prevent unknown users from accessing your store.


##### Steps:

- From your Shopify admin, go toSettings>Users.
- Click the user's name.
- ClickRevoke Accessnext to the device or application.
- ClickRevoketo confirm.

From your Shopify admin, go toSettings>Users.

Click the user's name.

ClickRevoke Accessnext to the device or application.

ClickRevoketo confirm.

Your users can't access your store using that device without logging in again.

### Roles

*Source: https://help.shopify.com/en/manual/your-account/users/roles*


*This section contains 8 subsection(s)*

### Permissions

*Source: https://help.shopify.com/en/manual/your-account/users/roles/permissions*


*This section contains 9 subsection(s)*

### Searching and filtering users

*Source: https://help.shopify.com/en/manual/your-account/users/searching-and-filtering-users*


## Searching and filtering users

You can filter, search, or sort users from theSettings>Usersindex page of your Shopify admin. Searching and filtering users can help you quickly find specific team members and manage their access.

Learn more aboutsearching, filtering, and sorting your list views in the Shopify admin.


### User statuses in the Shopify admin

The following table describes the statuses that users in your store or organization can have for the Shopify admin.


#### Search and filter in the Shopify admin

You can filter the user list or search for a user from theSettings>Userspage of your Shopify admin. You can filter your users in the following ways:

- Search by user name or email using the search bar.
- Filter by type using theUser typedrop-down menu option.
- Filter by role using theRoledrop-down menu option.
- Filter by two-step authentication using theSecuritydrop-down menu option.
- Filter by legacy access to migrate users to role-based access control using theLegacy accessdrop-down menu option.


##### Steps:

- From your Shopify admin, go toSettings>Users.
- Click theicon.
- Do any combination of the following actions:

From your Shopify admin, go toSettings>Users.

Click theicon.

Do any combination of the following actions:

- In the search bar, enter all or part of a user name or email address.
- ClickAdd filter +, click a filter option from the list, and then select filter value.
- ClickAdd filter +to add any additional filters.

- From theShopify app, tap>Settings.
- TapUsers.
- Do any combination of the following actions:

From theShopify app, tap>Settings.

TapUsers.

Do any combination of the following actions:

- In the search bar, enter all or part of a user name or email address.
- TapAdd filter +, tap a filter option from the list, and then select filter value.
- Tap+to add any additional filters.

- From theShopify app, tap>Settings.
- TapUsers.
- Do any combination of the following actions:

From theShopify app, tap>Settings.

TapUsers.

Do any combination of the following actions:

- In the search bar, enter all or part of a user name or email address.
- TapAdd filter +, tap a filter option from the list, and then select filter value.
- Tap+to add any additional filters.


### Change the sort order of users

You can change the sort order of your user list on theUsersindex page of your Shopify admin settings. By default, users are listed in alphabetical order by name from A-Z.


##### Steps:

- From your Shopify admin, go toSettings>Users.
- Click theicon, and then select an option from the list.

From your Shopify admin, go toSettings>Users.

Click theicon, and then select an option from the list.

- From theShopify app, tap>Settings.
- TapUsers.
- Tap theicon, and then select an option from the list.

From theShopify app, tap>Settings.

TapUsers.

Tap theicon, and then select an option from the list.

- From theShopify app, tap>Settings.
- TapUsers.
- Tap theicon, and then select an option from the list.

From theShopify app, tap>Settings.

TapUsers.

Tap theicon, and then select an option from the list.

### Security settings for users

*Source: https://help.shopify.com/en/manual/your-account/users/security*


*This section contains 4 subsection(s)*

### Collaborator accounts

*Source: https://help.shopify.com/en/manual/your-account/users/security/collaborator-accounts*


## Collaborator accounts

Collaborators areShopify Partnerswho you've allowed to access your store or organization. Collaborators accounts are similar to regular user account, but offer additional benefits. For example, Shopify Partners have access to training courses, Shopify's product roadmap, and other resources to help you run your business. Collaborators can log in to your store from their Partner Dashboard or from the Shopify mobile app. Collaborator access to your store can be managed and removed from your Shopify admin. Collaborators don't count towards your store'suser limit.

Onlyeligible userscan access and manage collaborator accounts.


### Considerations for collaborator accounts

Review the following considerations for adding collaborator accounts to your store or organization.


##### Note

To help ensure the security of your store, Partners must activatetwo-step authenticationto use a collaborator account. Two-step authentication helps prevent security breaches that can lead to unauthorized store access. Without two-step authentication activated, collaborators cannot log in to your store.


#### Collaborators accounts for both stores and organizations

- You cancreate rolesfor collaborators with the permissions that they require. For example, if a collaborator requires access to your shipping profiles, then you need to create a role with theView productsandManage settingspermissions. Collaborators can request and be given all available permissions in your store. Carefully consider which permissions a collaborator needs to complete their tasks. Learn more aboutstore-level permissions for roles.
- You must provide the collaborator witha request code. The collaborator must enter this code when they submit a collaborator request. Only the Partners who you share the code with can request access to your store. You can alsogenerate a new access code, so that anyone with an outdated access code can no longer request access to your store.
- Collaborators don't have access to Shopify POS.
- You can't transfer store or organization ownership to a collaborator.
- On theUsersindex page of your Shopify admin, filter byUser type>Collaboratorsfilter to display all the collaborator accounts on your store or organization.
- If a collaborator user hasn't logged into your store within 90 days, then their access will automatically expire. You can reinstate access for a collaborator user on theUsers and permissionspage by clicking on the user account, clicking on Actions andReactivate user.


#### Collaborators accounts for organizations

- Organization owners as well as users with theOrganization administratororganization role can edit and accept the auto-generated collaborator user role, or assign existing roles to a collaborator.
- Store owners and users with theStore user administratororganization role can only assign existing roles to a collaborator, but not edit or accept the auto-generated user role.
- You can't assign all roles to collaborators. Roles for collaborator accounts have the following restrictions:You can't assign organization roles to collaborators.You can't assign theStore user administratororganization role to collaborators. Learn more aboutadministrator roles.
- If your organization is on the Shopify Plus plan, then you can't assign collaborators togroups.
- Collaborator accounts are created per store based on the store access requests from the collaborators. The same collaborator can request access to multiple stores in your organization from their Partner dashboard.If you approve collaborator requests for multiple stores in your organization, then you'll have multiple collaborator accounts with the same name in your user index.You can't grant collaborators access to multiple stores.You can bulk assign the same user role to all of the collaborator user accounts across your organization.


#### Collaborator accounts for single stores

- Only the following types of users can view collaborator access requests or grant collaborator access to a single store:The store owner.Users with theAdministratorstore role.
- You can't assign theAdministratorstore role to collaborators.


### Manage collaborator requests

After a Shopify Partner submits a request to access your store, you receive an email about the request and a notification on your Shopify Home. You can manage collaborator requests in theUserssection of your Shopify admin byfiltering users with theRequestsstatus.

After a collaborator has been added to your store, you can change their assigned role at any time using the same steps as managing roles for other users. Learn more aboutmanaging roles.

Each collaborator request has an auto-generated user role based on the permissions requested by the collaborator. By default, the auto-generated role uses a<Collaborator name>x<Store name>naming convention. You can rename this role.


```
<Collaborator name>x<Store name>
```

You can accept or reject the request.

If a collaborator user hasn't logged into your store within 90 days, then their access will automatically expire. You can reinstate access for a collaborator user on theUsers and permissionspage by clicking on the user account, clicking on Actions andReactivate user.


#### Accept a collaborator request


##### Note

If an error message displays with the text "The role name already exists" when you accept a collaborator request, then you can remove the auto-generated role and assign one or more existing roles to the collaborator to grant them access.

To accept a collaborator request, the collaborator must have an assigned user role. Before you accept the request, you can review and edit permissions for the auto-generated user role, or assign one or more existing roles, and then remove the auto-generated role.


##### Steps:

- From your Shopify admin, go toSettings>Users.
- On theUsersindex page, click theRequestsstatus to filter open collaborator requests.
- Click the collaborator request that you want to manage.
- In theRolessection, manage the roles for the collaborator:

From your Shopify admin, go toSettings>Users.

On theUsersindex page, click theRequestsstatus to filter open collaborator requests.

Click the collaborator request that you want to manage.

In theRolessection, manage the roles for the collaborator:

- Review the auto-generated user role. You can edit any permissions that you want to adjust, and change the name of the user role.
- Assign one or more existing roles to the collaborator.
- Create a new user role and assign it to the collaborator.

- ClickAccept request.


#### Reject a collaborator request

If you reject a collaborator request, then the auto-generated user role for the collaborator is also removed.


##### Steps:

- From your Shopify admin, go toSettings>Users.
- On theUsersindex page, click theRequestsstatus to filter open collaborator requests.
- Click the collaborator request that you want to manage.
- ClickReject request.

From your Shopify admin, go toSettings>Users.

On theUsersindex page, click theRequestsstatus to filter open collaborator requests.

Click the collaborator request that you want to manage.

ClickReject request.


### Collaborator access code

You can assign a collaborator code in theSecuritysection of yourUserspage in your Shopify admin.

After the Partner, freelancer, or agency submits their collaborator request, you can accept or reject the request in theCollaboratorssection of your Shopify admin, where you can also find a list of your accepted collaborators.


##### Steps:

- From your Shopify admin, go toSettings>Users.
- Do one of the following:If your store is part of an organization, then clickUsers.If your store is not part of an organization, then clickUsers & permissions.
- ClickSecurity.
- Click the 4-digit code to copy it to your clipboard.
- Provide the 4-digit code to your collaborator.

From your Shopify admin, go toSettings>Users.

Do one of the following:

ClickSecurity.

Click the 4-digit code to copy it to your clipboard.

Provide the 4-digit code to your collaborator.


### Change collaborator access code

You can change your collaborator request code at any time by generating a new code. After you generate a new collaborator request code, any old codes no longer work.


##### Steps:

- From your Shopify admin, go toSettings>Users.
- ClickSecurity.
- In theCollaboratorssection, clickGenerate new code.

From your Shopify admin, go toSettings>Users.

ClickSecurity.

In theCollaboratorssection, clickGenerate new code.


### Remove a collaborator account

You can permanently remove a collaborator account from your store. You can't undo this action.

If you want to give a collaborator access again, then the collaborator needs to resend their collaborator request.


##### Steps:

- From your Shopify admin, go toSettings>Users.
- Do one of the following:If your store is part of an organization, then clickUsers.If your store is not part of an organization, then clickUsers & permissions.
- Click the collaborator's name.
- ClickRemove collaborator account.
- Enter your password, and then clickRemove.

From your Shopify admin, go toSettings>Users.

Do one of the following:

Click the collaborator's name.

ClickRemove collaborator account.

Enter your password, and then clickRemove.

The collaborator account is removed permanently from your store, and is no longer available from your Shopify admin. The collaborator's name and actions are still listed in any relevant timelines, such as thestore activity logandorder timeline.


### Collaborator FAQs

- What permissions should I give the freelancer or agency?
- Can I control a collaborator's access to specific apps and channels?
- Can a freelancer use a collaborator permission to log in to the Shopify app?
- I accidentally rejected a request from a freelancer or agency, how can I get it back?
- What should I do when I'm finished working with a collaborator?
- How do I report an issue with a freelancer or agency?
- I got an email from a freelancer or agency that I don't know or don't want to work with, what should I do?
- How do I reactivate an expired collaborator?
- I got an email from a freelancer or agency that I don't know or don't want to work with, what should I do?


#### What permissions should I give the freelancer or agency?

Give only the permissions that you feel comfortable giving. If a freelancer or agency asks for certain permissions, then there might be a good reason. If you aren't sure, then ask the freelancer or agency why they need the permissions.


#### Can I control a collaborator's access to specific apps and channels?

Yes. When you approve access, you canassign permissions for specific apps and channelsto give a collaborator access to only certain apps and channels.


#### Can a freelancer use a collaborator account to log in to the Shopify app?

Yes. However, collaborators must log in to your store at least one time through theStorespage in their Partner Dashboard before they can log in using the Shopify app.


#### I accidentally rejected a request from a freelancer or agency, how can I get it back?

Ask the freelancer or agency to contact Partner Support. Partner Support will adjust the Partner's account so the Partner can send you another request.


#### What should I do when I'm finished working with a collaborator?

If you no longer need help from the collaborator, thenremove their account. Otherwise, if a collaborator user hasn't logged into your store within 90 days, then their access will automatically expire.


#### How do I reactivate an expired collaborator?

You can reinstate access for a collaborator user via theUsers and permissionspage within your Admin settings, by clicking on the user account, clicking on Actions andReactivate user.


#### How do I report an issue with a freelancer or agency?

First, make sure that the problem isn't because of a communication issue or mismatched expectations. Shopify isn't directly responsible for issues with freelancers or agencies. However, if you believe that a Shopify Partner isn't following thePartner Program Agreement, then fill out theReport a Partner violation form.


#### I got an email from a freelancer or agency that I don't know or don't want to work with, what should I do?

Review the request and confirm that you don't want to work with them. If you aren't expecting a request, or if you don't recognize the sender, then you shouldn't accept their request.

### Role and permission requirements for managing users

*Source: https://help.shopify.com/en/manual/your-account/users/user-management-roles*


## Role and permission requirements for managing users

User management for stores or organizations is limited to the organization or store owner, administrator roles for the Shopify admin, and users with specific POS permissions for the Point of Sale sales channel.


### Eligibility requirements for user management

For stores on the Shopify Plus plan and for organizations, users exist at the organization level. The store owner and users with theStore user administratorrole can manage users only for the store that they own or stores that they're assigned to. Learn more about the different permissions foradministrator roles.


#### Shopify admin users

The following users can manage users in the Shopify admin:

- For single stores not on the Shopify Plus plan, the following types of users can manage users:Thestore owner.Users with theAdministratorstore role.
- For organizations, or for a store on the Shopify Plus plan, the following types of users can view and grant access requests:Theorganization owner.The store owner.Users with theOrganization administratororganization role.Users with theStore user administratororganization role.


#### Point of sale users


##### Plan requirement

This feature is available only for locations that are currently on theShopify POS Pro subscription.

The following types of users can manage POS staff from the Point of Sale channel or from Shopify POS:

- The store owner.
- The organization owner.
- POS staff with theManage Point of Sale staffPOS permission.

### Maximum number of users for each pricing plan

*Source: https://help.shopify.com/en/manual/your-account/users/users-plan-requirements*


## Maximum number of users for each pricing plan

The maximum number of users that you can add to your store or organization depends on yourpricing plan. Some user types don't count towards your total number of users.


### Considerations for user limitations

Review the following considerations for adding users to your store or organization:

- Users are available only on the Grow plan and higher.If your store is on either the Basic or Starter plan and require the ability to add users, then you'll need to upgrade to a higher plan such as Grow, Advanced, or Shopify Plus.
- When you downgrade your pricing plan to a plan with a lower user limit, users over the limit for your new plan will be suspended in the following order:Pending users, starting with the most recently invited user.Active users based on their last login date, starting with those who have been inactive for the longest period.


### Maximum number of Shopfy admin users on each plan

The maximum number of users that you can have in your Shopify admin depends on your store'spricing plan.


### Exempted user types

Certain user types don't count towards your total user limit, but might still have restrictions on the number of each type of user that you can add.

## Working with Shopify Partners

*Source: https://help.shopify.com/en/manual/your-account/working_with_Shopify_Partners*


## Working with Shopify Partners

TheShopify Partnersprogram has developers world-wide who build websites, apps, and themes that help you customize your store.

The Shopify Partners program has an expectation of high standards of quality, and Shopify Partners are required to follow thePartner Program Agreement. If a Shopify Partner doesn't follow the Partner Program agreement, then action can be taken following the policies and processes that are in place.

If you believe a that Shopify Partner isn't following the Partner Program Agreement, then fill out theReport a Partner violation form.

Learn more about finding Shopify Partners in thePartner Directory,appsfor your store, andthemes.
