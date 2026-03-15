# Chatbot Evaluation Results

## Evaluation Rubric

**Relevance (1-5)**  
1 = Completely unrelated  
3 = Partially relevant  
5 = Perfectly answers the question  

**Coherence (1-5)**  
1 = Hard to understand  
3 = Some grammatical issues  
5 = Clear and well written  

**Helpfulness (1-5)**  
1 = Not helpful  
3 = Somewhat helpful  
5 = Very helpful with actionable guidance  


| Query # | Customer Query | Prompting Method | Response | Relevance (1-5) | Coherence (1-5) | Helpfulness (1-5) |
|--------|----------------|-----------------|----------|-----------------|-----------------|------------------|
| 1 | How do I track my order? | Zero-Shot | To check the status of your order, log in to your account on our website, go to "My Orders", and click on the order number for which you'd like to track. You'll see an option to view tracking information or a link to track your package directly from the shipping carrier's website. | 5 | 5 | 5 |
| 1 | How do I track my order? | One-Shot | Our tracking information is available in the "Order Status" section of your account dashboard where you can view delivery status. | 5 | 5 | 5 |
| 2 | My discount code is not working at checkout. | Zero-Shot | I'm sorry to hear your discount code isn't working. Please check if the code is still valid or entered correctly. | 4 | 5 | 4 |
| 2 | My discount code is not working at checkout. | One-Shot | Please provide the discount code so we can verify its validity and assist you further. | 4 | 5 | 4 |
| 3 | Can I cancel my order after placing it? | Zero-Shot | Unfortunately orders cannot be cancelled once processed but you may contact support before shipping. | 4 | 4 | 4 |
| 3 | Can I cancel my order after placing it? | One-Shot | Orders cannot be cancelled once shipped, but you may contact support before shipping to attempt cancellation. | 5 | 5 | 4 |
| 4 | When will my order be delivered? | Zero-Shot | Please check your order confirmation email for shipping details or tracking updates. | 4 | 5 | 3 |
| 4 | When will my order be delivered? | One-Shot | Standard delivery usually takes 3–7 business days and you can track it in your account dashboard. | 5 | 5 | 4 |
| 5 | I received the wrong item in my package. | Zero-Shot | Please provide your order number and photo of the item so we can investigate. | 5 | 5 | 4 |
| 5 | I received the wrong item in my package. | One-Shot | Please contact support with your order number and a photo to arrange replacement or refund. | 5 | 5 | 5 |
| 6 | How do I return a product? | Zero-Shot | Log in to your account, go to order history, and select return item to start the process. | 5 | 5 | 5 |
| 6 | How do I return a product? | One-Shot | Go to order history, click return item, print return label, and ship the product back. | 5 | 5 | 5 |
| 7 | Where can I see my order history? | Zero-Shot | Log into your account and open the order history section to view previous purchases. | 5 | 5 | 4 |
| 7 | Where can I see my order history? | One-Shot | Open your account dashboard and click the orders section to see your order history. | 5 | 5 | 4 |
| 8 | My payment failed but money was deducted. | Zero-Shot | Please provide your payment method and order details so we can investigate the transaction. | 4 | 5 | 4 |
| 8 | My payment failed but money was deducted. | One-Shot | Please share your order number so we can check the transaction and assist with refund or reprocessing. | 5 | 5 | 4 |
| 9 | Do you offer international shipping? | Zero-Shot | Yes, we offer international shipping. Please see the shipping page for details. | 5 | 5 | 4 |
| 9 | Do you offer international shipping? | One-Shot | Yes, we ship internationally and provide tracking information after shipping. | 5 | 5 | 4 |
| 10 | How long does delivery usually take? | Zero-Shot | Standard shipping usually takes about 3–5 business days. | 5 | 5 | 4 |
| 10 | How long does delivery usually take? | One-Shot | Standard delivery takes 3–7 days while expedited shipping takes 2–3 days. | 5 | 5 | 5 |
| 11 | I forgot my account password. | Zero-Shot | Click the "Forgot Password" link on the login page to reset your password. | 5 | 5 | 5 |
| 11 | I forgot my account password. | One-Shot | Use the "Forgot Password" option on the login page and follow the reset instructions. | 5 | 5 | 5 |
| 12 | Can I change the shipping address after ordering? | Zero-Shot | Shipping addresses cannot be changed after placing the order. | 4 | 4 | 3 |
| 12 | Can I change the shipping address after ordering? | One-Shot | If your order hasn't shipped yet, contact support immediately to update the address. | 5 | 5 | 4 |
| 13 | The product I want is out of stock. | Zero-Shot | The item is currently out of stock but we can notify you when it returns. | 4 | 5 | 3 |
| 13 | The product I want is out of stock. | One-Shot | We can notify you when the product is restocked or suggest alternatives. | 5 | 5 | 4 |
| 14 | How do I apply a promo code? | Zero-Shot | Enter the promo code in the discount section of your cart before checkout. | 5 | 5 | 5 |
| 14 | How do I apply a promo code? | One-Shot | Enter the code in the "Discount Code" field at checkout. | 5 | 5 | 5 |
| 15 | Is there a warranty on electronics? | Zero-Shot | Electronics do not include warranty but support is available for issues. | 4 | 4 | 3 |
| 15 | Is there a warranty on electronics? | One-Shot | Electronics include a 30-day satisfaction guarantee. | 4 | 5 | 4 |
| 16 | Can I exchange a product instead of returning it? | Zero-Shot | Exchanges are not available but support can help with alternatives. | 3 | 4 | 3 |
| 16 | Can I exchange a product instead of returning it? | One-Shot | Exchanges are possible if the item is unused and tags are attached. | 5 | 5 | 4 |
| 17 | My order status hasn't updated for days. | Zero-Shot | Please provide your order number so we can investigate the delay. | 4 | 5 | 4 |
| 17 | My order status hasn't updated for days. | One-Shot | Check your order history or contact support for updates. | 4 | 5 | 3 |
| 18 | How do I contact customer support? | Zero-Shot | Use the Help section or contact us via email or phone. | 5 | 5 | 4 |
| 18 | How do I contact customer support? | One-Shot | Contact us through the help page, email, phone, or live chat. | 5 | 5 | 5 |
| 19 | Can I place an order without creating an account? | Zero-Shot | Yes, you can checkout as a guest. | 5 | 5 | 4 |
| 19 | Can I place an order without creating an account? | One-Shot | Yes, guest checkout is available though creating an account provides benefits. | 5 | 5 | 5 |
| 20 | Why was my order cancelled? | Zero-Shot | Please provide order details so we can check why it was cancelled. | 4 | 5 | 4 |
| 20 | Why was my order cancelled? | One-Shot | Orders may be cancelled due to payment or address issues; please share your order number for assistance. | 5 | 5 | 4 |
