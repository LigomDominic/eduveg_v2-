# KYC Verification Setup Guide - Flutterwave Integration

This guide explains how to configure real-time NIN and BVN verification for the EduFlex platform using Flutterwave.

## Overview

The platform now includes real-time verification of National Identification Numbers (NIN) and Bank Verification Numbers (BVN) during user registration using Flutterwave's identity verification API. This ensures compliance with Nigerian regulatory requirements and enhances security.

## Verification Provider

The system uses **Flutterwave** for identity verification:
- **Flutterwave** (https://flutterwave.com) - Payment gateway and identity verification service
- Uses your existing Flutterwave account and API credentials
- Supports both sandbox (testing) and live (production) environments

## Configuration

### Step 1: Flutterwave Account Setup

1. **Create/Login to Flutterwave Account**: 
   - Visit https://flutterwave.com
   - Sign up or log in to your account

2. **Obtain API Credentials**:
   - Navigate to your Flutterwave dashboard
   - Go to Settings > API Keys
   - Copy your **Secret Key** (not the public key)
   - Note your environment (Sandbox or Live)

### Step 2: Configure Environment Variables

Add the following environment variables to your `.env` file or system environment:

```bash
# Flutterwave Configuration (for KYC verification)
FLUTTERWAVE_SECRET_KEY=your_flutterwave_secret_key_here
FLUTTERWAVE_ENVIRONMENT=sandbox  # Options: sandbox or live

# Environment
FLASK_ENV=production  # Set to 'production' to enforce verification (development allows registration without API)
```

**Note**: The system uses the same Flutterwave credentials that you use for payment processing. No separate API keys are needed for verification.

### Step 3: Verify Flutterwave API Endpoints

The system uses Flutterwave's KYC endpoints:
- **BVN Verification**: `/v3/kyc/bvn`
- **NIN Verification**: `/v3/kyc/nin`

**Important Notes**:
- Flutterwave's BVN verification may require user consent via the iGree platform (mandated by CBN)
- For registration flow, the system uses direct verification endpoints
- If consent flow is required, you may need to implement a two-step process (initiate consent, then verify)

### Step 4: Testing in Sandbox

1. Set `FLUTTERWAVE_ENVIRONMENT=sandbox`
2. Use Flutterwave's test credentials
3. Test with sample NIN/BVN numbers provided by Flutterwave
4. Verify the response format matches expectations

## How It Works

### Registration Flow

1. User enters NIN or BVN during registration
2. System validates format (11 digits)
3. System checks for duplicates in database
4. **Real-time verification** is performed via API:
   - NIN is verified against NIMC database (via provider)
   - BVN is verified against bank database (via provider)
5. If verification succeeds:
   - User account is created
   - `kyc_verified` is set to `True`
   - `kyc_verified_at` timestamp is recorded
6. If verification fails:
   - Registration is blocked
   - User receives error message
   - No account is created

### Verification Behavior

- **Development Mode**: If API keys are not configured, registration can proceed without verification (with a warning)
- **Production Mode**: Verification is mandatory. Registration fails if API is unavailable or verification fails

## Error Handling

The system handles various error scenarios:

- **Invalid Format**: NIN/BVN must be exactly 11 digits
- **API Timeout**: 10-second timeout, user can retry
- **API Unavailable**: In production, registration fails. In development, proceeds with warning
- **Verification Failed**: Registration is blocked with clear error message
- **Duplicate NIN/BVN**: Registration is blocked if already registered

## Testing

### Test Without API (Development)

1. Don't set API keys
2. Set `FLASK_ENV=development`
3. Registration will proceed with a warning

### Test With API (Production-like)

1. Set API keys in environment variables
2. Set `FLASK_ENV=production`
3. Use valid test NIN/BVN from your provider
4. Verify registration succeeds
5. Test with invalid NIN/BVN to ensure failure

## API Response Format

The verification service expects Flutterwave API responses in this format:

### Flutterwave Success Response
```json
{
  "status": "success",
  "message": "BVN details fetched",
  "data": {
    "first_name": "John",
    "last_name": "Doe",
    "bvn": "12345678901",
    "date_of_birth": "01-01-1990",
    "phone_number": "08012345678",
    "email": "john@example.com"
  }
}
```

### Flutterwave Error Response
```json
{
  "status": "error",
  "message": "BVN verification failed",
  "data": null
}
```

**Note**: The system automatically handles Flutterwave's response format and extracts verification status from the `status` field.

## Security Considerations

1. **API Keys**: Store API keys securely, never commit to version control
2. **Data Privacy**: NIN/BVN data is encrypted and stored securely
3. **Rate Limiting**: Consider implementing rate limiting for verification requests
4. **Logging**: Verification attempts are logged for audit purposes

## Troubleshooting

### "Verification service is not configured"
- Check that `FLUTTERWAVE_SECRET_KEY` is set in environment variables
- Verify the secret key is correct (not the public key)
- Restart the application after setting environment variables
- Ensure you're using the secret key from the correct environment (sandbox vs live)

### "Verification service timed out"
- Check your internet connection
- Verify Flutterwave API is operational (check status page)
- Check if firewall is blocking requests to `api.flutterwave.com`
- Timeout is set to 15 seconds - this should be sufficient for most cases

### "BVN verification failed" or "NIN verification failed"
- Verify the NIN/BVN number is correct (11 digits)
- Check Flutterwave dashboard for API usage and errors
- Ensure your Flutterwave account has KYC verification enabled
- For BVN: Note that CBN requires consent via iGree platform - direct verification may not work for all cases
- Check Flutterwave API documentation for specific error codes
- Contact Flutterwave support if issue persists

### "Invalid BVN format" or "Invalid NIN format"
- Ensure NIN/BVN contains exactly 11 digits
- Remove any spaces, dashes, or special characters
- The system automatically cleans the input, but verify the source data

### Sandbox vs Live Environment Issues
- Ensure `FLUTTERWAVE_ENVIRONMENT` matches your API key environment
- Sandbox keys only work with sandbox environment
- Live keys only work with live environment
- Test thoroughly in sandbox before switching to live

## Support

For issues with:
- **Platform Integration**: Check application logs and error messages
- **API Provider**: Contact your verification provider's support team
- **Configuration**: Review this guide and environment variable settings

## Next Steps

1. **Set up Flutterwave Account** (if not already done)
   - Create account at https://flutterwave.com
   - Obtain secret key from dashboard

2. **Configure Environment Variables**
   - Add `FLUTTERWAVE_SECRET_KEY` to your environment
   - Set `FLUTTERWAVE_ENVIRONMENT` (sandbox for testing, live for production)

3. **Test in Sandbox**
   - Use Flutterwave's test credentials
   - Test with sample NIN/BVN numbers
   - Verify responses are handled correctly

4. **Switch to Live Environment**
   - Update `FLUTTERWAVE_ENVIRONMENT=live`
   - Use live secret key
   - Test with real NIN/BVN numbers

5. **Monitor Performance**
   - Track verification success rates
   - Monitor API response times
   - Check Flutterwave dashboard for usage and errors

## Important Notes

- **BVN Consent Flow**: As of March 2023, CBN mandates consent via iGree platform for BVN verification. The current implementation uses direct verification. If consent flow is required, you may need to implement a two-step process.

- **Cost**: Flutterwave charges per verification (typically N50 per BVN verification). Monitor your usage in the dashboard.

- **Rate Limits**: Be aware of Flutterwave's API rate limits. Implement appropriate retry logic if needed.

- **Data Privacy**: Ensure compliance with NDPR (Nigeria Data Protection Regulation) when handling NIN/BVN data.

