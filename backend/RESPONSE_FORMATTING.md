# Response Formatting Guide

## Markdown Support

The client now automatically formats assistant responses with proper markdown rendering:

### Supported Formatting

1. **Bold Text** - Use `**text**`
   ```
   This is **important** information
   → Displays as: This is <strong>important</strong> information
   ```

2. **Line Breaks** - Automatically preserved
   ```
   Line 1
   Line 2
   → Displays on separate lines
   ```

3. **Bullet Points** - Use `*` or numbers
   ```
   * Feature 1
   * Feature 2
   * Feature 3
   → Displays as proper list with bullets
   ```

4. **Numbered Lists** - Use `1.`, `2.`, etc.
   ```
   1. First step
   2. Second step
   3. Third step
   → Displays as numbered list
   ```

5. **Code** - Use backticks
   ```
   Use `shopify_api_key` to connect
   → Displays with gray background
   ```

## Styling Applied

- **Font**: System default, 14px
- **Line Height**: 1.6 (readable spacing)
- **Bold Text**: Blue (#667eea), 600 weight
- **Lists**: Proper indentation and bullets
- **Code**: Light gray background with monospace font
- **Blockquotes**: Blue left border with indentation

## Example Response Rendering

### Before (Raw):
```
Ask me anything about Shopify

Connected to backend ✓
12
Uh oh... 😅 I'm not sure how to interpret "12" in the world of online stores! I'm a Shopify assistant, so I'm best at answering questions about your business – like products, orders, or setting up your shop. What Shopify query do you have for me today? 🤔
hello
Hello there! It sounds like you're ready to dive into managing your Shopify store. A) **Quick Answer:** Shopify offers...
```

### After (Formatted):
```
Ask me anything about Shopify

Connected to backend ✓

12

Uh oh... 😅 I'm not sure how to interpret "12" in the world of online stores! I'm a Shopify assistant, so I'm best at answering questions about your business – like products, orders, or setting up your shop. What Shopify query do you have for me today? 🤔

hello

Hello there! It sounds like you're ready to dive into managing your Shopify store. 

A) Quick Answer:
   Shopify offers comprehensive tools and features...

B) Step-by-Step Guide:
   While there isn't a single "start" button...

   • Products: To add, edit, and organize inventory
   • Orders: To view, process, and fulfill purchases
   • Customers: To manage customer database
```

## HTML Elements Generated

The `formatMarkdown()` function converts:

| Input | Output |
|-------|--------|
| `**text**` | `<strong>text</strong>` |
| `\n` | `<br>` |
| `* item` | `<ul><li>item</li></ul>` |
| `1. item` | `<ol><li>item</li></ol>` |
| `text\n\ntext` | `<p>text</p><p>text</p>` |

## CSS Classes

```css
.message.assistant {
    line-height: 1.6;           /* Better readability */
    white-space: pre-wrap;      /* Preserve formatting */
    overflow-wrap: break-word;  /* Wrap long text */
}

.message.assistant strong {
    color: #667eea;             /* Blue bold text */
    font-weight: 600;
}

.message.assistant ul, .message.assistant ol {
    margin: 8px 0 8px 20px;     /* List spacing */
    padding-left: 20px;
}

.message.assistant code {
    background: #f0f0f0;        /* Light gray background */
    color: #d63384;             /* Red text */
    padding: 2px 6px;
}
```

## Security

✓ HTML escaping applied first to prevent XSS attacks
✓ Only safe markdown syntax parsed
✓ User messages still use `textContent` (no HTML)

## Performance

- Formatting is done client-side
- No additional network requests
- Incremental rendering as chunks arrive
- Minimal CPU overhead

## Testing

To test with curl:
```bash
curl -X POST http://localhost:8000/chat/stream \
  -H "Content-Type: application/json" \
  -d '{"message": "What features does Shopify have?"}'
```

Response will be formatted automatically with:
- **Bold** key points
- Proper line breaks
- Lists with bullets
- Clean paragraphs
