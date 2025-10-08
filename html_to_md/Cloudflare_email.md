## https://developers.cloudflare.com/email-routing/

    Overview Â· Cloudflare Email Routing docs






  [Skip to content](#_top)

[![](/_astro/logo.p_ySeMR1.svg)  Cloudflare Docs](/) 

Search

[Docs Directory](/products/)[APIs](https://developers.cloudflare.com/api/)[SDKs](/fundamentals/api/reference/sdks/)Help

 [Log in](https://dash.cloudflare.com/)   Select theme   DarkLightAuto

        

[**Email Routing**](/email-routing/)   

* [Overview](/email-routing/)
* Get started

   
  + [Overview](/email-routing/get-started/)
  + [Enable Email Routing](/email-routing/get-started/enable-email-routing/)
  + [Test Email Routing](/email-routing/get-started/test-email-routing/)
  + [Analytics](/email-routing/get-started/email-routing-analytics/)
  + [Audit logs](/email-routing/get-started/audit-logs/)
* Setup

   
  + [Overview](/email-routing/setup/)
  + [Configure rules and addresses](/email-routing/setup/email-routing-addresses/)
  + [DNS records](/email-routing/setup/email-routing-dns-records/)
  + [Disable Email Routing](/email-routing/setup/disable-email-routing/)
  + [Configure MTA-STS](/email-routing/setup/mta-sts/)
  + [Subdomains](/email-routing/setup/subdomains/)
* Email Workers

   
  + [Overview](/email-routing/email-workers/)
  + [Enable Email Workers](/email-routing/email-workers/enable-email-workers/)
  + [Edit Email Workers](/email-routing/email-workers/edit-email-workers/)
  + [Reply to emails from Workers](/email-routing/email-workers/reply-email-workers/)
  + [Send emails from Workers](/email-routing/email-workers/send-email-workers/)
  + [Runtime API](/email-routing/email-workers/runtime-api/)
  + [Local Development Beta](/email-routing/email-workers/local-development/)
  + [Demos](/email-routing/email-workers/demos/)
* Troubleshooting

   
  + [Overview](/email-routing/troubleshooting/)
  + [DNS records](/email-routing/troubleshooting/email-routing-dns-records/)
  + [SPF records](/email-routing/troubleshooting/email-routing-spf-records/)
* [Limits](/email-routing/limits/)
* [Postmaster](/email-routing/postmaster/)
* [API reference â API](/api/resources/email_routing/subresources/addresses/methods/list/)
* LLM resources

   
  + [llms.txt](/llms.txt)
  + [prompt.txt](/workers/prompt.txt)
  + [Email Routing llms-full.txt](/email-routing/llms-full.txt)
  + [Developer Platform llms-full.txt](/developer-platform/llms-full.txt)

 

[GitHub](https://github.com/cloudflare/cloudflare-docs)[X.com](https://x.com/cloudflare)[YouTube](https://www.youtube.com/cloudflare)

  Select theme   DarkLightAuto

On this page

* [Overview](#_top)
* [Features](#features)
* [Related products](#related-products)

On this page
------------

* [Overview](#_top)
* [Features](#features)
* [Related products](#related-products)
   
 

Was this helpful?
-----------------

   

[Edit](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/index.mdx)  [Issue](https://github.com/cloudflare/cloudflare-docs/issues/new/choose)

1. [Products](/products/)
2. [Email Routing](/email-routing/)
    Page options

Cloudflare Email Routing
========================

Create custom email addresses for your domain and route incoming emails to your preferred mailbox.

Available on all plans

Cloudflare Email Routing is designed to simplify the way you create and manage email addresses, without needing to keep an eye on additional mailboxes. With Email Routing, you can create any number of custom email addresses to use in situations where you do not want to share your primary email address, such as when you subscribe to a new service or newsletter. Emails are then routed to your preferred email inbox, without you ever having to expose your primary email address.

Email Routing is free and private by design. Cloudflare will not store or access the emails routed to your inbox.

It is available to all Cloudflare customers [using Cloudflare as an authoritative nameserver](/dns/zone-setups/full-setup/).

---

Features
--------

### Email Workers

Leverage the power of Cloudflare Workers to implement any logic you need to process your emails. Create rules as complex or simple as you need.

[Use Email Workers](/email-routing/email-workers/)

### Custom addresses

With Email Routing you can have many custom email addresses to use for specific situations.

[Use Custom addresses](/email-routing/get-started/enable-email-routing/)

### Analytics

Email Routing includes metrics to help you check on your email traffic history.

[Use Analytics](/email-routing/get-started/email-routing-analytics/)

---

Related products
----------------

**[Email Security](/cloudflare-one/email-security/)** 

Cloudflare Email Security is a cloud based service that stops phishing attacks, the biggest cybersecurity threat, across all traffic vectors - email, web and network.

**[DNS](/dns/)** 

Email Routing is available to customers using Cloudflare as an authoritative nameserver.

Was this helpful?
-----------------

[Edit page](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/index.mdx)

Last updated: Mar 24, 2025

[Next   
 Get started](/email-routing/get-started/)

* **Resources**
* [API](/api/)
* [New to Cloudflare?](/fundamentals/)
* [Products](/products/)
* [Sponsorships](/sponsorships/)
* [Open Source](https://github.com/cloudflare)

* **Support**
* [Help Center](https://support.cloudflare.com/)
* [System Status](https://www.cloudflarestatus.com/)
* [Compliance](https://www.cloudflare.com/trust-hub/compliance-resources/)
* [GDPR](https://www.cloudflare.com/trust-hub/gdpr/)

* **Company**
* [cloudflare.com](https://www.cloudflare.com/)
* [Our team](https://www.cloudflare.com/people/)
* [Careers](https://www.cloudflare.com/careers/)

* **Tools**
* [Cloudflare Radar](https://radar.cloudflare.com/)
* [Speed Test](https://speed.cloudflare.com/)
* [Is BGP Safe Yet?](https://isbgpsafeyet.com/)
* [RPKI Toolkit](https://rpki.cloudflare.com/)
* [Certificate Transparency](https://ct.cloudflare.com/)

* **Community**
* [X](https://x.com/cloudflare)
* [Discord](http://discord.cloudflare.com/)
* [YouTube](https://www.youtube.com/cloudflare)
* [GitHub](https://github.com/cloudflare/cloudflare-docs)

* 2025 Cloudflare, Inc.
* [Privacy Policy](https://www.cloudflare.com/privacypolicy/)
* [Terms of Use](https://www.cloudflare.com/website-terms/)
* [Report Security Issues](https://www.cloudflare.com/disclosure/)
* [Trademark](https://www.cloudflare.com/trademark/)
* ![privacy options](/_astro/privacyoptions.BU_YGpVA_22PXh4.svg) Cookie Settings

 

---

## https://developers.cloudflare.com/email-routing/get-started/

    Get started Â· Cloudflare Email Routing docs






  [Skip to content](#_top)

[![](/_astro/logo.p_ySeMR1.svg)  Cloudflare Docs](/) 

Search

[Docs Directory](/products/)[APIs](https://developers.cloudflare.com/api/)[SDKs](/fundamentals/api/reference/sdks/)Help

 [Log in](https://dash.cloudflare.com/)   Select theme   DarkLightAuto

        

[**Email Routing**](/email-routing/)   

* [Overview](/email-routing/)
* Get started

   
  + [Overview](/email-routing/get-started/)
  + [Enable Email Routing](/email-routing/get-started/enable-email-routing/)
  + [Test Email Routing](/email-routing/get-started/test-email-routing/)
  + [Analytics](/email-routing/get-started/email-routing-analytics/)
  + [Audit logs](/email-routing/get-started/audit-logs/)
* Setup

   
  + [Overview](/email-routing/setup/)
  + [Configure rules and addresses](/email-routing/setup/email-routing-addresses/)
  + [DNS records](/email-routing/setup/email-routing-dns-records/)
  + [Disable Email Routing](/email-routing/setup/disable-email-routing/)
  + [Configure MTA-STS](/email-routing/setup/mta-sts/)
  + [Subdomains](/email-routing/setup/subdomains/)
* Email Workers

   
  + [Overview](/email-routing/email-workers/)
  + [Enable Email Workers](/email-routing/email-workers/enable-email-workers/)
  + [Edit Email Workers](/email-routing/email-workers/edit-email-workers/)
  + [Reply to emails from Workers](/email-routing/email-workers/reply-email-workers/)
  + [Send emails from Workers](/email-routing/email-workers/send-email-workers/)
  + [Runtime API](/email-routing/email-workers/runtime-api/)
  + [Local Development Beta](/email-routing/email-workers/local-development/)
  + [Demos](/email-routing/email-workers/demos/)
* Troubleshooting

   
  + [Overview](/email-routing/troubleshooting/)
  + [DNS records](/email-routing/troubleshooting/email-routing-dns-records/)
  + [SPF records](/email-routing/troubleshooting/email-routing-spf-records/)
* [Limits](/email-routing/limits/)
* [Postmaster](/email-routing/postmaster/)
* [API reference â API](/api/resources/email_routing/subresources/addresses/methods/list/)
* LLM resources

   
  + [llms.txt](/llms.txt)
  + [prompt.txt](/workers/prompt.txt)
  + [Email Routing llms-full.txt](/email-routing/llms-full.txt)
  + [Developer Platform llms-full.txt](/developer-platform/llms-full.txt)

 

[GitHub](https://github.com/cloudflare/cloudflare-docs)[X.com](https://x.com/cloudflare)[YouTube](https://www.youtube.com/cloudflare)

  Select theme   DarkLightAuto

On this page

* [Overview](#_top)

On this page
------------

* [Overview](#_top)
   
 

Was this helpful?
-----------------

   

[Edit](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/get-started/index.mdx)  [Issue](https://github.com/cloudflare/cloudflare-docs/issues/new/choose)

1. [Products](/products/)
2. â¦
3. [Email Routing](/email-routing/)
4. [Get started](/email-routing/get-started/)
    Page options

Get started
===========

To enable Email Routing, start by creating a custom email address linked to a destination address or Email Worker. This forms an **email rule**. You can enable or disable rules from the Cloudflare dashboard. Refer to [Enable Email Routing](/email-routing/get-started/enable-email-routing) for more details.

Custom addresses you create with Email Routing work as forward addresses only. Emails sent to custom addresses are forwarded by Email Routing to your destination inbox. Cloudflare does not process outbound email, and does not have an SMTP server.

The first time you access Email Routing, you will see a wizard guiding you through the process of creating email rules. You can skip the wizard and add rules manually.

If you need to pause Email Routing or offboard to another service, refer to [Disable Email Routing](/email-routing/setup/disable-email-routing/).

* [Enable Email Routing](/email-routing/get-started/enable-email-routing/)
* [Test Email Routing](/email-routing/get-started/test-email-routing/)
* [Analytics](/email-routing/get-started/email-routing-analytics/)
* [Audit logs](/email-routing/get-started/audit-logs/)

Was this helpful?
-----------------

[Edit page](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/get-started/index.mdx)

Last updated: Aug 13, 2024

[Previous   
 Overview](/email-routing/)   [Next   
 Enable Email Routing](/email-routing/get-started/enable-email-routing/)

* **Resources**
* [API](/api/)
* [New to Cloudflare?](/fundamentals/)
* [Products](/products/)
* [Sponsorships](/sponsorships/)
* [Open Source](https://github.com/cloudflare)

* **Support**
* [Help Center](https://support.cloudflare.com/)
* [System Status](https://www.cloudflarestatus.com/)
* [Compliance](https://www.cloudflare.com/trust-hub/compliance-resources/)
* [GDPR](https://www.cloudflare.com/trust-hub/gdpr/)

* **Company**
* [cloudflare.com](https://www.cloudflare.com/)
* [Our team](https://www.cloudflare.com/people/)
* [Careers](https://www.cloudflare.com/careers/)

* **Tools**
* [Cloudflare Radar](https://radar.cloudflare.com/)
* [Speed Test](https://speed.cloudflare.com/)
* [Is BGP Safe Yet?](https://isbgpsafeyet.com/)
* [RPKI Toolkit](https://rpki.cloudflare.com/)
* [Certificate Transparency](https://ct.cloudflare.com/)

* **Community**
* [X](https://x.com/cloudflare)
* [Discord](http://discord.cloudflare.com/)
* [YouTube](https://www.youtube.com/cloudflare)
* [GitHub](https://github.com/cloudflare/cloudflare-docs)

* 2025 Cloudflare, Inc.
* [Privacy Policy](https://www.cloudflare.com/privacypolicy/)
* [Terms of Use](https://www.cloudflare.com/website-terms/)
* [Report Security Issues](https://www.cloudflare.com/disclosure/)
* [Trademark](https://www.cloudflare.com/trademark/)
* ![privacy options](/_astro/privacyoptions.BU_YGpVA_22PXh4.svg) Cookie Settings

 

---

## https://developers.cloudflare.com/email-routing/get-started/enable-email-routing/

    Enable Email Routing Â· Cloudflare Email Routing docs






  [Skip to content](#_top)

[![](/_astro/logo.p_ySeMR1.svg)  Cloudflare Docs](/) 

Search

[Docs Directory](/products/)[APIs](https://developers.cloudflare.com/api/)[SDKs](/fundamentals/api/reference/sdks/)Help

 [Log in](https://dash.cloudflare.com/)   Select theme   DarkLightAuto

        

[**Email Routing**](/email-routing/)   

* [Overview](/email-routing/)
* Get started

   
  + [Overview](/email-routing/get-started/)
  + [Enable Email Routing](/email-routing/get-started/enable-email-routing/)
  + [Test Email Routing](/email-routing/get-started/test-email-routing/)
  + [Analytics](/email-routing/get-started/email-routing-analytics/)
  + [Audit logs](/email-routing/get-started/audit-logs/)
* Setup

   
  + [Overview](/email-routing/setup/)
  + [Configure rules and addresses](/email-routing/setup/email-routing-addresses/)
  + [DNS records](/email-routing/setup/email-routing-dns-records/)
  + [Disable Email Routing](/email-routing/setup/disable-email-routing/)
  + [Configure MTA-STS](/email-routing/setup/mta-sts/)
  + [Subdomains](/email-routing/setup/subdomains/)
* Email Workers

   
  + [Overview](/email-routing/email-workers/)
  + [Enable Email Workers](/email-routing/email-workers/enable-email-workers/)
  + [Edit Email Workers](/email-routing/email-workers/edit-email-workers/)
  + [Reply to emails from Workers](/email-routing/email-workers/reply-email-workers/)
  + [Send emails from Workers](/email-routing/email-workers/send-email-workers/)
  + [Runtime API](/email-routing/email-workers/runtime-api/)
  + [Local Development Beta](/email-routing/email-workers/local-development/)
  + [Demos](/email-routing/email-workers/demos/)
* Troubleshooting

   
  + [Overview](/email-routing/troubleshooting/)
  + [DNS records](/email-routing/troubleshooting/email-routing-dns-records/)
  + [SPF records](/email-routing/troubleshooting/email-routing-spf-records/)
* [Limits](/email-routing/limits/)
* [Postmaster](/email-routing/postmaster/)
* [API reference â API](/api/resources/email_routing/subresources/addresses/methods/list/)
* LLM resources

   
  + [llms.txt](/llms.txt)
  + [prompt.txt](/workers/prompt.txt)
  + [Email Routing llms-full.txt](/email-routing/llms-full.txt)
  + [Developer Platform llms-full.txt](/developer-platform/llms-full.txt)

 

[GitHub](https://github.com/cloudflare/cloudflare-docs)[X.com](https://x.com/cloudflare)[YouTube](https://www.youtube.com/cloudflare)

  Select theme   DarkLightAuto

On this page

* [Overview](#_top)

On this page
------------

* [Overview](#_top)
   
 

Was this helpful?
-----------------

   

[Edit](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/get-started/enable-email-routing.mdx)  [Issue](https://github.com/cloudflare/cloudflare-docs/issues/new/choose)

1. [Products](/products/)
2. â¦
3. [Email Routing](/email-routing/)
4. [Get started](/email-routing/get-started/)
5. [Enable Email Routing](/email-routing/get-started/enable-email-routing/)
    Page options

Enable Email Routing
====================

Important

Enabling Email Routing adds the appropriate `MX` records to the DNS settings of your zone in order for the service to work. You can [change these `MX` records](/email-routing/setup/email-routing-dns-records/) at any time. However, depending on how you configure them, Email Routing might stop working.

1. Log in to the [Cloudflare dashboard â](https://dash.cloudflare.com/) and select your account and domain.
2. Go to **Email** > **Email Routing**.
3. Review the records that will be added to your zone.
4. Select **Add records and enable**.
5. Go to **Routing rules**.
6. For **Custom addresses**, select **Create address**.
7. Enter the custom email address you want to use (for example, `my-new-email@example.com`).
8. In **Destination addresses**, enter the full email address you want your emails to be forwarded to â for example, `your-name@example.com`.

   Notes

   If you have several destination addresses linked to the same custom email address (rule), Email Routing will only process the most recent rule. To avoid this, do not link several destination addresses to the same custom address.

   The current implementation of email forwarding only supports a single destination address per custom address. To forward a custom address to multiple destinations you must create a Workers script to redirect the email to each destination. All the destinations used in the Workers script must be already validated.
9. Select **Save**.
10. Cloudflare will send a verification email to the address provided in the **Destination address** field. You must verify your email address before being able to proceed.
11. In the verification email Cloudflare sent you, select **Verify email address** > **Go to Email Routing** to activate Email Routing.
12. Your Destination address should now show **Verified**, under **Status**. Select **Continue**.
13. Cloudflare needs to add the relevant `MX` and `TXT` records to DNS records for Email Routing to work. This step is automatic and is only needed the first time you configure Email Routing. It is meant to ensure you have the proper records configured in your zone. Select **Add records and finish**.

Email Routing is now enabled. You can add other custom addresses to your account.

Note

When Email Routing is configured and running, no other email services can be active in the domain you are configuring. If there are other `MX` records already configured in DNS, Cloudflare will ask you if you wish to delete them. If you do not delete existing `MX` records, Email Routing will not be enabled.

Was this helpful?
-----------------

[Edit page](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/get-started/enable-email-routing.mdx)

Last updated: Jan 21, 2025

[Previous   
 Get started](/email-routing/get-started/)   [Next   
 Test Email Routing](/email-routing/get-started/test-email-routing/)

* **Resources**
* [API](/api/)
* [New to Cloudflare?](/fundamentals/)
* [Products](/products/)
* [Sponsorships](/sponsorships/)
* [Open Source](https://github.com/cloudflare)

* **Support**
* [Help Center](https://support.cloudflare.com/)
* [System Status](https://www.cloudflarestatus.com/)
* [Compliance](https://www.cloudflare.com/trust-hub/compliance-resources/)
* [GDPR](https://www.cloudflare.com/trust-hub/gdpr/)

* **Company**
* [cloudflare.com](https://www.cloudflare.com/)
* [Our team](https://www.cloudflare.com/people/)
* [Careers](https://www.cloudflare.com/careers/)

* **Tools**
* [Cloudflare Radar](https://radar.cloudflare.com/)
* [Speed Test](https://speed.cloudflare.com/)
* [Is BGP Safe Yet?](https://isbgpsafeyet.com/)
* [RPKI Toolkit](https://rpki.cloudflare.com/)
* [Certificate Transparency](https://ct.cloudflare.com/)

* **Community**
* [X](https://x.com/cloudflare)
* [Discord](http://discord.cloudflare.com/)
* [YouTube](https://www.youtube.com/cloudflare)
* [GitHub](https://github.com/cloudflare/cloudflare-docs)

* 2025 Cloudflare, Inc.
* [Privacy Policy](https://www.cloudflare.com/privacypolicy/)
* [Terms of Use](https://www.cloudflare.com/website-terms/)
* [Report Security Issues](https://www.cloudflare.com/disclosure/)
* [Trademark](https://www.cloudflare.com/trademark/)
* ![privacy options](/_astro/privacyoptions.BU_YGpVA_22PXh4.svg) Cookie Settings

 

---

## https://developers.cloudflare.com/email-routing/get-started/test-email-routing/

    Test Email Routing Â· Cloudflare Email Routing docs






  [Skip to content](#_top)

[![](/_astro/logo.p_ySeMR1.svg)  Cloudflare Docs](/) 

Search

[Docs Directory](/products/)[APIs](https://developers.cloudflare.com/api/)[SDKs](/fundamentals/api/reference/sdks/)Help

 [Log in](https://dash.cloudflare.com/)   Select theme   DarkLightAuto

        

[**Email Routing**](/email-routing/)   

* [Overview](/email-routing/)
* Get started

   
  + [Overview](/email-routing/get-started/)
  + [Enable Email Routing](/email-routing/get-started/enable-email-routing/)
  + [Test Email Routing](/email-routing/get-started/test-email-routing/)
  + [Analytics](/email-routing/get-started/email-routing-analytics/)
  + [Audit logs](/email-routing/get-started/audit-logs/)
* Setup

   
  + [Overview](/email-routing/setup/)
  + [Configure rules and addresses](/email-routing/setup/email-routing-addresses/)
  + [DNS records](/email-routing/setup/email-routing-dns-records/)
  + [Disable Email Routing](/email-routing/setup/disable-email-routing/)
  + [Configure MTA-STS](/email-routing/setup/mta-sts/)
  + [Subdomains](/email-routing/setup/subdomains/)
* Email Workers

   
  + [Overview](/email-routing/email-workers/)
  + [Enable Email Workers](/email-routing/email-workers/enable-email-workers/)
  + [Edit Email Workers](/email-routing/email-workers/edit-email-workers/)
  + [Reply to emails from Workers](/email-routing/email-workers/reply-email-workers/)
  + [Send emails from Workers](/email-routing/email-workers/send-email-workers/)
  + [Runtime API](/email-routing/email-workers/runtime-api/)
  + [Local Development Beta](/email-routing/email-workers/local-development/)
  + [Demos](/email-routing/email-workers/demos/)
* Troubleshooting

   
  + [Overview](/email-routing/troubleshooting/)
  + [DNS records](/email-routing/troubleshooting/email-routing-dns-records/)
  + [SPF records](/email-routing/troubleshooting/email-routing-spf-records/)
* [Limits](/email-routing/limits/)
* [Postmaster](/email-routing/postmaster/)
* [API reference â API](/api/resources/email_routing/subresources/addresses/methods/list/)
* LLM resources

   
  + [llms.txt](/llms.txt)
  + [prompt.txt](/workers/prompt.txt)
  + [Email Routing llms-full.txt](/email-routing/llms-full.txt)
  + [Developer Platform llms-full.txt](/developer-platform/llms-full.txt)

 

[GitHub](https://github.com/cloudflare/cloudflare-docs)[X.com](https://x.com/cloudflare)[YouTube](https://www.youtube.com/cloudflare)

  Select theme   DarkLightAuto

On this page

* [Overview](#_top)

On this page
------------

* [Overview](#_top)
   
 

Was this helpful?
-----------------

   

[Edit](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/get-started/test-email-routing.mdx)  [Issue](https://github.com/cloudflare/cloudflare-docs/issues/new/choose)

1. [Products](/products/)
2. â¦
3. [Email Routing](/email-routing/)
4. [Get started](/email-routing/get-started/)
5. [Test Email Routing](/email-routing/get-started/test-email-routing/)
    Page options

Test Email Routing
==================

To test that your configuration is working properly, send an email to the custom address [you set up in the dashboard](/email-routing/get-started/enable-email-routing/). You should send your test email from a different address than the one you specified as the destination address.

For example, if you set up `your-name@gmail.com` as the destination address, do not send your test email from that same Gmail account. Send a test email to that destination address from another email account (for example, `your-name@outlook.com`).

The reason for this is that some email providers will discard what they interpret as an incoming duplicate email and will not show it in your inbox, making it seem like Email Routing is not working properly.

Was this helpful?
-----------------

[Edit page](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/get-started/test-email-routing.mdx)

Last updated: Aug 13, 2024

[Previous   
 Enable Email Routing](/email-routing/get-started/enable-email-routing/)   [Next   
 Analytics](/email-routing/get-started/email-routing-analytics/)

* **Resources**
* [API](/api/)
* [New to Cloudflare?](/fundamentals/)
* [Products](/products/)
* [Sponsorships](/sponsorships/)
* [Open Source](https://github.com/cloudflare)

* **Support**
* [Help Center](https://support.cloudflare.com/)
* [System Status](https://www.cloudflarestatus.com/)
* [Compliance](https://www.cloudflare.com/trust-hub/compliance-resources/)
* [GDPR](https://www.cloudflare.com/trust-hub/gdpr/)

* **Company**
* [cloudflare.com](https://www.cloudflare.com/)
* [Our team](https://www.cloudflare.com/people/)
* [Careers](https://www.cloudflare.com/careers/)

* **Tools**
* [Cloudflare Radar](https://radar.cloudflare.com/)
* [Speed Test](https://speed.cloudflare.com/)
* [Is BGP Safe Yet?](https://isbgpsafeyet.com/)
* [RPKI Toolkit](https://rpki.cloudflare.com/)
* [Certificate Transparency](https://ct.cloudflare.com/)

* **Community**
* [X](https://x.com/cloudflare)
* [Discord](http://discord.cloudflare.com/)
* [YouTube](https://www.youtube.com/cloudflare)
* [GitHub](https://github.com/cloudflare/cloudflare-docs)

* 2025 Cloudflare, Inc.
* [Privacy Policy](https://www.cloudflare.com/privacypolicy/)
* [Terms of Use](https://www.cloudflare.com/website-terms/)
* [Report Security Issues](https://www.cloudflare.com/disclosure/)
* [Trademark](https://www.cloudflare.com/trademark/)
* ![privacy options](/_astro/privacyoptions.BU_YGpVA_22PXh4.svg) Cookie Settings

 

---

## https://developers.cloudflare.com/email-routing/get-started/email-routing-analytics/

    Email Routing analytics Â· Cloudflare Email Routing docs






  [Skip to content](#_top)

[![](/_astro/logo.p_ySeMR1.svg)  Cloudflare Docs](/) 

Search

[Docs Directory](/products/)[APIs](https://developers.cloudflare.com/api/)[SDKs](/fundamentals/api/reference/sdks/)Help

 [Log in](https://dash.cloudflare.com/)   Select theme   DarkLightAuto

        

[**Email Routing**](/email-routing/)   

* [Overview](/email-routing/)
* Get started

   
  + [Overview](/email-routing/get-started/)
  + [Enable Email Routing](/email-routing/get-started/enable-email-routing/)
  + [Test Email Routing](/email-routing/get-started/test-email-routing/)
  + [Analytics](/email-routing/get-started/email-routing-analytics/)
  + [Audit logs](/email-routing/get-started/audit-logs/)
* Setup

   
  + [Overview](/email-routing/setup/)
  + [Configure rules and addresses](/email-routing/setup/email-routing-addresses/)
  + [DNS records](/email-routing/setup/email-routing-dns-records/)
  + [Disable Email Routing](/email-routing/setup/disable-email-routing/)
  + [Configure MTA-STS](/email-routing/setup/mta-sts/)
  + [Subdomains](/email-routing/setup/subdomains/)
* Email Workers

   
  + [Overview](/email-routing/email-workers/)
  + [Enable Email Workers](/email-routing/email-workers/enable-email-workers/)
  + [Edit Email Workers](/email-routing/email-workers/edit-email-workers/)
  + [Reply to emails from Workers](/email-routing/email-workers/reply-email-workers/)
  + [Send emails from Workers](/email-routing/email-workers/send-email-workers/)
  + [Runtime API](/email-routing/email-workers/runtime-api/)
  + [Local Development Beta](/email-routing/email-workers/local-development/)
  + [Demos](/email-routing/email-workers/demos/)
* Troubleshooting

   
  + [Overview](/email-routing/troubleshooting/)
  + [DNS records](/email-routing/troubleshooting/email-routing-dns-records/)
  + [SPF records](/email-routing/troubleshooting/email-routing-spf-records/)
* [Limits](/email-routing/limits/)
* [Postmaster](/email-routing/postmaster/)
* [API reference â API](/api/resources/email_routing/subresources/addresses/methods/list/)
* LLM resources

   
  + [llms.txt](/llms.txt)
  + [prompt.txt](/workers/prompt.txt)
  + [Email Routing llms-full.txt](/email-routing/llms-full.txt)
  + [Developer Platform llms-full.txt](/developer-platform/llms-full.txt)

 

[GitHub](https://github.com/cloudflare/cloudflare-docs)[X.com](https://x.com/cloudflare)[YouTube](https://www.youtube.com/cloudflare)

  Select theme   DarkLightAuto

On this page

* [Overview](#_top)
* [Email Routing summary](#email-routing-summary)
* [Activity Log](#activity-log)

On this page
------------

* [Overview](#_top)
* [Email Routing summary](#email-routing-summary)
* [Activity Log](#activity-log)
   
 

Was this helpful?
-----------------

   

[Edit](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/get-started/email-routing-analytics.mdx)  [Issue](https://github.com/cloudflare/cloudflare-docs/issues/new/choose)

1. [Products](/products/)
2. â¦
3. [Email Routing](/email-routing/)
4. [Get started](/email-routing/get-started/)
5. [Analytics](/email-routing/get-started/email-routing-analytics/)
    Page options

Analytics
=========

The Overview page shows you a summary of your account. You can check details such as how many custom and destination addresses you have configured, as well as the status of your routing service.

Email Routing summary
---------------------

In Email Routing summary you can check metrics related the number of emails received, forwarded, dropped, and rejected. To filter this information by time interval, select the drop-down menu. You can choose preset periods between the previous 30 minutes and 30 days, as well as a custom date range.

Activity Log
------------

This section allows you to sort through emails received, and check Email Routing actions - for example, `Forwarded`, `Dropped`, or `Rejected`. Select a specific email to expand its details and check information regarding the [SPF â](https://datatracker.ietf.org/doc/html/rfc7208), [DKIM â](https://datatracker.ietf.org/doc/html/rfc6376), and [DMARC â](https://datatracker.ietf.org/doc/html/rfc7489) statuses. Depending on the information shown, you can opt to mark an email as spam or block the sender.

Was this helpful?
-----------------

[Edit page](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/get-started/email-routing-analytics.mdx)

Last updated: Aug 13, 2024

[Previous   
 Test Email Routing](/email-routing/get-started/test-email-routing/)   [Next   
 Audit logs](/email-routing/get-started/audit-logs/)

* **Resources**
* [API](/api/)
* [New to Cloudflare?](/fundamentals/)
* [Products](/products/)
* [Sponsorships](/sponsorships/)
* [Open Source](https://github.com/cloudflare)

* **Support**
* [Help Center](https://support.cloudflare.com/)
* [System Status](https://www.cloudflarestatus.com/)
* [Compliance](https://www.cloudflare.com/trust-hub/compliance-resources/)
* [GDPR](https://www.cloudflare.com/trust-hub/gdpr/)

* **Company**
* [cloudflare.com](https://www.cloudflare.com/)
* [Our team](https://www.cloudflare.com/people/)
* [Careers](https://www.cloudflare.com/careers/)

* **Tools**
* [Cloudflare Radar](https://radar.cloudflare.com/)
* [Speed Test](https://speed.cloudflare.com/)
* [Is BGP Safe Yet?](https://isbgpsafeyet.com/)
* [RPKI Toolkit](https://rpki.cloudflare.com/)
* [Certificate Transparency](https://ct.cloudflare.com/)

* **Community**
* [X](https://x.com/cloudflare)
* [Discord](http://discord.cloudflare.com/)
* [YouTube](https://www.youtube.com/cloudflare)
* [GitHub](https://github.com/cloudflare/cloudflare-docs)

* 2025 Cloudflare, Inc.
* [Privacy Policy](https://www.cloudflare.com/privacypolicy/)
* [Terms of Use](https://www.cloudflare.com/website-terms/)
* [Report Security Issues](https://www.cloudflare.com/disclosure/)
* [Trademark](https://www.cloudflare.com/trademark/)
* ![privacy options](/_astro/privacyoptions.BU_YGpVA_22PXh4.svg) Cookie Settings

 

---

## https://developers.cloudflare.com/email-routing/get-started/audit-logs/

    Email Routing audit logs Â· Cloudflare Email Routing docs






  [Skip to content](#_top)

[![](/_astro/logo.p_ySeMR1.svg)  Cloudflare Docs](/) 

Search

[Docs Directory](/products/)[APIs](https://developers.cloudflare.com/api/)[SDKs](/fundamentals/api/reference/sdks/)Help

 [Log in](https://dash.cloudflare.com/)   Select theme   DarkLightAuto

        

[**Email Routing**](/email-routing/)   

* [Overview](/email-routing/)
* Get started

   
  + [Overview](/email-routing/get-started/)
  + [Enable Email Routing](/email-routing/get-started/enable-email-routing/)
  + [Test Email Routing](/email-routing/get-started/test-email-routing/)
  + [Analytics](/email-routing/get-started/email-routing-analytics/)
  + [Audit logs](/email-routing/get-started/audit-logs/)
* Setup

   
  + [Overview](/email-routing/setup/)
  + [Configure rules and addresses](/email-routing/setup/email-routing-addresses/)
  + [DNS records](/email-routing/setup/email-routing-dns-records/)
  + [Disable Email Routing](/email-routing/setup/disable-email-routing/)
  + [Configure MTA-STS](/email-routing/setup/mta-sts/)
  + [Subdomains](/email-routing/setup/subdomains/)
* Email Workers

   
  + [Overview](/email-routing/email-workers/)
  + [Enable Email Workers](/email-routing/email-workers/enable-email-workers/)
  + [Edit Email Workers](/email-routing/email-workers/edit-email-workers/)
  + [Reply to emails from Workers](/email-routing/email-workers/reply-email-workers/)
  + [Send emails from Workers](/email-routing/email-workers/send-email-workers/)
  + [Runtime API](/email-routing/email-workers/runtime-api/)
  + [Local Development Beta](/email-routing/email-workers/local-development/)
  + [Demos](/email-routing/email-workers/demos/)
* Troubleshooting

   
  + [Overview](/email-routing/troubleshooting/)
  + [DNS records](/email-routing/troubleshooting/email-routing-dns-records/)
  + [SPF records](/email-routing/troubleshooting/email-routing-spf-records/)
* [Limits](/email-routing/limits/)
* [Postmaster](/email-routing/postmaster/)
* [API reference â API](/api/resources/email_routing/subresources/addresses/methods/list/)
* LLM resources

   
  + [llms.txt](/llms.txt)
  + [prompt.txt](/workers/prompt.txt)
  + [Email Routing llms-full.txt](/email-routing/llms-full.txt)
  + [Developer Platform llms-full.txt](/developer-platform/llms-full.txt)

 

[GitHub](https://github.com/cloudflare/cloudflare-docs)[X.com](https://x.com/cloudflare)[YouTube](https://www.youtube.com/cloudflare)

  Select theme   DarkLightAuto

On this page

* [Overview](#_top)

On this page
------------

* [Overview](#_top)
   
 

Was this helpful?
-----------------

   

[Edit](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/get-started/audit-logs.mdx)  [Issue](https://github.com/cloudflare/cloudflare-docs/issues/new/choose)

1. [Products](/products/)
2. â¦
3. [Email Routing](/email-routing/)
4. [Get started](/email-routing/get-started/)
5. [Audit logs](/email-routing/get-started/audit-logs/)
    Page options

Audit logs
==========

Audit logs for Email Routing are available in the [Cloudflare dashboard â](https://dash.cloudflare.com/?account=audit-log). The following changes to Email Routing will be displayed:

* Add/edit Rule
* Add address
* Address change status
* Enable/disable/unlock zone

Refer to [Review audit logs](/fundamentals/account/account-security/review-audit-logs/) for more information.

Was this helpful?
-----------------

[Edit page](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/get-started/audit-logs.mdx)

Last updated: May 29, 2025

[Previous   
 Analytics](/email-routing/get-started/email-routing-analytics/)   [Next   
 Setup](/email-routing/setup/)

* **Resources**
* [API](/api/)
* [New to Cloudflare?](/fundamentals/)
* [Products](/products/)
* [Sponsorships](/sponsorships/)
* [Open Source](https://github.com/cloudflare)

* **Support**
* [Help Center](https://support.cloudflare.com/)
* [System Status](https://www.cloudflarestatus.com/)
* [Compliance](https://www.cloudflare.com/trust-hub/compliance-resources/)
* [GDPR](https://www.cloudflare.com/trust-hub/gdpr/)

* **Company**
* [cloudflare.com](https://www.cloudflare.com/)
* [Our team](https://www.cloudflare.com/people/)
* [Careers](https://www.cloudflare.com/careers/)

* **Tools**
* [Cloudflare Radar](https://radar.cloudflare.com/)
* [Speed Test](https://speed.cloudflare.com/)
* [Is BGP Safe Yet?](https://isbgpsafeyet.com/)
* [RPKI Toolkit](https://rpki.cloudflare.com/)
* [Certificate Transparency](https://ct.cloudflare.com/)

* **Community**
* [X](https://x.com/cloudflare)
* [Discord](http://discord.cloudflare.com/)
* [YouTube](https://www.youtube.com/cloudflare)
* [GitHub](https://github.com/cloudflare/cloudflare-docs)

* 2025 Cloudflare, Inc.
* [Privacy Policy](https://www.cloudflare.com/privacypolicy/)
* [Terms of Use](https://www.cloudflare.com/website-terms/)
* [Report Security Issues](https://www.cloudflare.com/disclosure/)
* [Trademark](https://www.cloudflare.com/trademark/)
* ![privacy options](/_astro/privacyoptions.BU_YGpVA_22PXh4.svg) Cookie Settings

 

---

## https://developers.cloudflare.com/email-routing/setup/

    Setup Â· Cloudflare Email Routing docs






  [Skip to content](#_top)

[![](/_astro/logo.p_ySeMR1.svg)  Cloudflare Docs](/) 

Search

[Docs Directory](/products/)[APIs](https://developers.cloudflare.com/api/)[SDKs](/fundamentals/api/reference/sdks/)Help

 [Log in](https://dash.cloudflare.com/)   Select theme   DarkLightAuto

        

[**Email Routing**](/email-routing/)   

* [Overview](/email-routing/)
* Get started

   
  + [Overview](/email-routing/get-started/)
  + [Enable Email Routing](/email-routing/get-started/enable-email-routing/)
  + [Test Email Routing](/email-routing/get-started/test-email-routing/)
  + [Analytics](/email-routing/get-started/email-routing-analytics/)
  + [Audit logs](/email-routing/get-started/audit-logs/)
* Setup

   
  + [Overview](/email-routing/setup/)
  + [Configure rules and addresses](/email-routing/setup/email-routing-addresses/)
  + [DNS records](/email-routing/setup/email-routing-dns-records/)
  + [Disable Email Routing](/email-routing/setup/disable-email-routing/)
  + [Configure MTA-STS](/email-routing/setup/mta-sts/)
  + [Subdomains](/email-routing/setup/subdomains/)
* Email Workers

   
  + [Overview](/email-routing/email-workers/)
  + [Enable Email Workers](/email-routing/email-workers/enable-email-workers/)
  + [Edit Email Workers](/email-routing/email-workers/edit-email-workers/)
  + [Reply to emails from Workers](/email-routing/email-workers/reply-email-workers/)
  + [Send emails from Workers](/email-routing/email-workers/send-email-workers/)
  + [Runtime API](/email-routing/email-workers/runtime-api/)
  + [Local Development Beta](/email-routing/email-workers/local-development/)
  + [Demos](/email-routing/email-workers/demos/)
* Troubleshooting

   
  + [Overview](/email-routing/troubleshooting/)
  + [DNS records](/email-routing/troubleshooting/email-routing-dns-records/)
  + [SPF records](/email-routing/troubleshooting/email-routing-spf-records/)
* [Limits](/email-routing/limits/)
* [Postmaster](/email-routing/postmaster/)
* [API reference â API](/api/resources/email_routing/subresources/addresses/methods/list/)
* LLM resources

   
  + [llms.txt](/llms.txt)
  + [prompt.txt](/workers/prompt.txt)
  + [Email Routing llms-full.txt](/email-routing/llms-full.txt)
  + [Developer Platform llms-full.txt](/developer-platform/llms-full.txt)

 

[GitHub](https://github.com/cloudflare/cloudflare-docs)[X.com](https://x.com/cloudflare)[YouTube](https://www.youtube.com/cloudflare)

  Select theme   DarkLightAuto

On this page

* [Overview](#_top)

On this page
------------

* [Overview](#_top)
   
 

Was this helpful?
-----------------

   

[Edit](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/setup/index.mdx)  [Issue](https://github.com/cloudflare/cloudflare-docs/issues/new/choose)

1. [Products](/products/)
2. â¦
3. [Email Routing](/email-routing/)
4. [Setup](/email-routing/setup/)
    Page options

Setup
=====

* [Configure rules and addresses](/email-routing/setup/email-routing-addresses/)
* [DNS records](/email-routing/setup/email-routing-dns-records/)
* [Disable Email Routing](/email-routing/setup/disable-email-routing/)
* [Configure MTA-STS](/email-routing/setup/mta-sts/)
* [Subdomains](/email-routing/setup/subdomains/)

Was this helpful?
-----------------

[Edit page](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/setup/index.mdx)

Last updated: Aug 13, 2024

[Previous   
 Audit logs](/email-routing/get-started/audit-logs/)   [Next   
 Configure rules and addresses](/email-routing/setup/email-routing-addresses/)

* **Resources**
* [API](/api/)
* [New to Cloudflare?](/fundamentals/)
* [Products](/products/)
* [Sponsorships](/sponsorships/)
* [Open Source](https://github.com/cloudflare)

* **Support**
* [Help Center](https://support.cloudflare.com/)
* [System Status](https://www.cloudflarestatus.com/)
* [Compliance](https://www.cloudflare.com/trust-hub/compliance-resources/)
* [GDPR](https://www.cloudflare.com/trust-hub/gdpr/)

* **Company**
* [cloudflare.com](https://www.cloudflare.com/)
* [Our team](https://www.cloudflare.com/people/)
* [Careers](https://www.cloudflare.com/careers/)

* **Tools**
* [Cloudflare Radar](https://radar.cloudflare.com/)
* [Speed Test](https://speed.cloudflare.com/)
* [Is BGP Safe Yet?](https://isbgpsafeyet.com/)
* [RPKI Toolkit](https://rpki.cloudflare.com/)
* [Certificate Transparency](https://ct.cloudflare.com/)

* **Community**
* [X](https://x.com/cloudflare)
* [Discord](http://discord.cloudflare.com/)
* [YouTube](https://www.youtube.com/cloudflare)
* [GitHub](https://github.com/cloudflare/cloudflare-docs)

* 2025 Cloudflare, Inc.
* [Privacy Policy](https://www.cloudflare.com/privacypolicy/)
* [Terms of Use](https://www.cloudflare.com/website-terms/)
* [Report Security Issues](https://www.cloudflare.com/disclosure/)
* [Trademark](https://www.cloudflare.com/trademark/)
* ![privacy options](/_astro/privacyoptions.BU_YGpVA_22PXh4.svg) Cookie Settings

 

---

## https://developers.cloudflare.com/email-routing/setup/email-routing-addresses/

    Configure rules and addresses Â· Cloudflare Email Routing docs






  [Skip to content](#_top)

[![](/_astro/logo.p_ySeMR1.svg)  Cloudflare Docs](/) 

Search

[Docs Directory](/products/)[APIs](https://developers.cloudflare.com/api/)[SDKs](/fundamentals/api/reference/sdks/)Help

 [Log in](https://dash.cloudflare.com/)   Select theme   DarkLightAuto

        

[**Email Routing**](/email-routing/)   

* [Overview](/email-routing/)
* Get started

   
  + [Overview](/email-routing/get-started/)
  + [Enable Email Routing](/email-routing/get-started/enable-email-routing/)
  + [Test Email Routing](/email-routing/get-started/test-email-routing/)
  + [Analytics](/email-routing/get-started/email-routing-analytics/)
  + [Audit logs](/email-routing/get-started/audit-logs/)
* Setup

   
  + [Overview](/email-routing/setup/)
  + [Configure rules and addresses](/email-routing/setup/email-routing-addresses/)
  + [DNS records](/email-routing/setup/email-routing-dns-records/)
  + [Disable Email Routing](/email-routing/setup/disable-email-routing/)
  + [Configure MTA-STS](/email-routing/setup/mta-sts/)
  + [Subdomains](/email-routing/setup/subdomains/)
* Email Workers

   
  + [Overview](/email-routing/email-workers/)
  + [Enable Email Workers](/email-routing/email-workers/enable-email-workers/)
  + [Edit Email Workers](/email-routing/email-workers/edit-email-workers/)
  + [Reply to emails from Workers](/email-routing/email-workers/reply-email-workers/)
  + [Send emails from Workers](/email-routing/email-workers/send-email-workers/)
  + [Runtime API](/email-routing/email-workers/runtime-api/)
  + [Local Development Beta](/email-routing/email-workers/local-development/)
  + [Demos](/email-routing/email-workers/demos/)
* Troubleshooting

   
  + [Overview](/email-routing/troubleshooting/)
  + [DNS records](/email-routing/troubleshooting/email-routing-dns-records/)
  + [SPF records](/email-routing/troubleshooting/email-routing-spf-records/)
* [Limits](/email-routing/limits/)
* [Postmaster](/email-routing/postmaster/)
* [API reference â API](/api/resources/email_routing/subresources/addresses/methods/list/)
* LLM resources

   
  + [llms.txt](/llms.txt)
  + [prompt.txt](/workers/prompt.txt)
  + [Email Routing llms-full.txt](/email-routing/llms-full.txt)
  + [Developer Platform llms-full.txt](/developer-platform/llms-full.txt)

 

[GitHub](https://github.com/cloudflare/cloudflare-docs)[X.com](https://x.com/cloudflare)[YouTube](https://www.youtube.com/cloudflare)

  Select theme   DarkLightAuto

On this page

* [Overview](#_top)
* [Custom addresses](#custom-addresses) 
  + [Email rule actions](#email-rule-actions)
  + [Disable an email rule](#disable-an-email-rule)
  + [Edit custom addresses](#edit-custom-addresses)
* [Catch-all address](#catch-all-address)
* [Destination addresses](#destination-addresses)

On this page
------------

* [Overview](#_top)
* [Custom addresses](#custom-addresses) 
  + [Email rule actions](#email-rule-actions)
  + [Disable an email rule](#disable-an-email-rule)
  + [Edit custom addresses](#edit-custom-addresses)
* [Catch-all address](#catch-all-address)
* [Destination addresses](#destination-addresses)
   
 

Was this helpful?
-----------------

   

[Edit](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/setup/email-routing-addresses.mdx)  [Issue](https://github.com/cloudflare/cloudflare-docs/issues/new/choose)

1. [Products](/products/)
2. â¦
3. [Email Routing](/email-routing/)
4. [Setup](/email-routing/setup/)
5. [Configure rules and addresses](/email-routing/setup/email-routing-addresses/)
    Page options

Configure rules and addresses
=============================

An email rule is a pair of a custom email address and a destination address, or a custom email address with an Email Worker. This allows you to route emails to your preferred inbox, or apply logic through Email Workers before deciding what should happen to your emails. You can have multiple custom addresses, to route email from specific providers to specific mail inboxes.

Custom addresses
----------------

1. Log in to the [Cloudflare dashboard â](https://dash.cloudflare.com/) and select your account and domain.
2. Go to **Email** > **Email Routing** > **Routes**.
3. Select **Create address**.
4. In **Custom address**, enter the custom email address you want to use (for example, `my-new-email`).
5. In the **Action** drop-down menu, choose what this email rule should do. Refer to [Email rule actions](#email-rule-actions) for more information.
6. In **Destination**, choose the email address or Email Worker you want your emails to be forwarded to â for example, `your-name@gmail.com`. You can only choose a destination address you have already verified. To add a new destination address, refer to [Destination addresses](#destination-addresses).

Note

If you have more than one destination address linked to the same custom address, Email Routing will only process the most recent rule. This means only the most recent pair of custom address and destination address (rule) will receive your forwarded emails. To avoid this, do not link more than one destination address to the same custom address.

### Email rule actions

When creating an email rule, you must specify an **Action**:

* *Send to an email*: Emails will be routed to your destination address. This is the default action.
* *Send to a Worker*: Emails will be processed by the logic in your [Email Worker](/email-routing/email-workers).
* *Drop*: Deletes emails sent to the custom address without routing them. This can be useful if you want to make an email address appear valid for privacy reasons.

Note

To prevent spamming unintended recipients, all email rules are automatically disabled until the destination address is validated by the user.

### Disable an email rule

1. Log in to the [Cloudflare dashboard â](https://dash.cloudflare.com/) and select your account and domain.
2. Go to **Email** > **Email Routing** > **Routes**.
3. In **Custom addresses**, identify the email rule you want to pause, and toggle the status button to **Disabled**.

Your email rule is now disabled. It will not forward emails to a destination address or Email Worker. To forward emails again, toggle the email rule status button to **Active**.

### Edit custom addresses

1. Log in to the [Cloudflare dashboard â](https://dash.cloudflare.com/) and select your account and domain.
2. Go to **Email** > **Email Routing** > **Routes**.
3. In **Custom addresses**, identify the email rule you want to edit, and select **Edit**.
4. Make the appropriate changes to this custom address.

Catch-all address
-----------------

When you enable this feature, Email Routing will catch variations of email addresses to make them valid for the specified domain. For example, if you created an email rule for `info@example.com` and a sender accidentally types `ifno@example.com`, the email will still be correctly handled if you have **Catch-all addresses** enabled.

To enable Catch-all addresses:

1. Log in to the [Cloudflare dashboard â](https://dash.cloudflare.com/) and select your account and domain.
2. Go to **Email** > **Email Routing** > **Routes**.
3. Enable **Catch-all address**, so it shows as **Active**.
4. In the **Action** drop-down menu, select what to do with these emails. Refer to [Email rule actions](#email-rule-actions) for more information.
5. Select **Save**.

Destination addresses
---------------------

This section lets you manage your destination addresses. It lists all email addresses already verified, as well as email addresses pending verification. You can resend verification emails or delete destination addresses.

Destination addresses are shared at the account level, and can be reused with any other domain in your account. This means the same destination address will be available to different domains in your account.

To prevent spam, email rules do not become active until after the destination address has been verified. Cloudflare sends a verification email to destination addresses specified in **Custom addresses**. You have to select **Verify email address** in that email to activate a destination address.

Note

Deleting a destination address automatically disables all email rules that use that email address as destination.

Was this helpful?
-----------------

[Edit page](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/setup/email-routing-addresses.mdx)

Last updated: Nov 20, 2024

[Previous   
 Setup](/email-routing/setup/)   [Next   
 DNS records](/email-routing/setup/email-routing-dns-records/)

* **Resources**
* [API](/api/)
* [New to Cloudflare?](/fundamentals/)
* [Products](/products/)
* [Sponsorships](/sponsorships/)
* [Open Source](https://github.com/cloudflare)

* **Support**
* [Help Center](https://support.cloudflare.com/)
* [System Status](https://www.cloudflarestatus.com/)
* [Compliance](https://www.cloudflare.com/trust-hub/compliance-resources/)
* [GDPR](https://www.cloudflare.com/trust-hub/gdpr/)

* **Company**
* [cloudflare.com](https://www.cloudflare.com/)
* [Our team](https://www.cloudflare.com/people/)
* [Careers](https://www.cloudflare.com/careers/)

* **Tools**
* [Cloudflare Radar](https://radar.cloudflare.com/)
* [Speed Test](https://speed.cloudflare.com/)
* [Is BGP Safe Yet?](https://isbgpsafeyet.com/)
* [RPKI Toolkit](https://rpki.cloudflare.com/)
* [Certificate Transparency](https://ct.cloudflare.com/)

* **Community**
* [X](https://x.com/cloudflare)
* [Discord](http://discord.cloudflare.com/)
* [YouTube](https://www.youtube.com/cloudflare)
* [GitHub](https://github.com/cloudflare/cloudflare-docs)

* 2025 Cloudflare, Inc.
* [Privacy Policy](https://www.cloudflare.com/privacypolicy/)
* [Terms of Use](https://www.cloudflare.com/website-terms/)
* [Report Security Issues](https://www.cloudflare.com/disclosure/)
* [Trademark](https://www.cloudflare.com/trademark/)
* ![privacy options](/_astro/privacyoptions.BU_YGpVA_22PXh4.svg) Cookie Settings

 

---

## https://developers.cloudflare.com/email-routing/setup/email-routing-dns-records/

    Email DNS records Â· Cloudflare Email Routing docs






  [Skip to content](#_top)

[![](/_astro/logo.p_ySeMR1.svg)  Cloudflare Docs](/) 

Search

[Docs Directory](/products/)[APIs](https://developers.cloudflare.com/api/)[SDKs](/fundamentals/api/reference/sdks/)Help

 [Log in](https://dash.cloudflare.com/)   Select theme   DarkLightAuto

        

[**Email Routing**](/email-routing/)   

* [Overview](/email-routing/)
* Get started

   
  + [Overview](/email-routing/get-started/)
  + [Enable Email Routing](/email-routing/get-started/enable-email-routing/)
  + [Test Email Routing](/email-routing/get-started/test-email-routing/)
  + [Analytics](/email-routing/get-started/email-routing-analytics/)
  + [Audit logs](/email-routing/get-started/audit-logs/)
* Setup

   
  + [Overview](/email-routing/setup/)
  + [Configure rules and addresses](/email-routing/setup/email-routing-addresses/)
  + [DNS records](/email-routing/setup/email-routing-dns-records/)
  + [Disable Email Routing](/email-routing/setup/disable-email-routing/)
  + [Configure MTA-STS](/email-routing/setup/mta-sts/)
  + [Subdomains](/email-routing/setup/subdomains/)
* Email Workers

   
  + [Overview](/email-routing/email-workers/)
  + [Enable Email Workers](/email-routing/email-workers/enable-email-workers/)
  + [Edit Email Workers](/email-routing/email-workers/edit-email-workers/)
  + [Reply to emails from Workers](/email-routing/email-workers/reply-email-workers/)
  + [Send emails from Workers](/email-routing/email-workers/send-email-workers/)
  + [Runtime API](/email-routing/email-workers/runtime-api/)
  + [Local Development Beta](/email-routing/email-workers/local-development/)
  + [Demos](/email-routing/email-workers/demos/)
* Troubleshooting

   
  + [Overview](/email-routing/troubleshooting/)
  + [DNS records](/email-routing/troubleshooting/email-routing-dns-records/)
  + [SPF records](/email-routing/troubleshooting/email-routing-spf-records/)
* [Limits](/email-routing/limits/)
* [Postmaster](/email-routing/postmaster/)
* [API reference â API](/api/resources/email_routing/subresources/addresses/methods/list/)
* LLM resources

   
  + [llms.txt](/llms.txt)
  + [prompt.txt](/workers/prompt.txt)
  + [Email Routing llms-full.txt](/email-routing/llms-full.txt)
  + [Developer Platform llms-full.txt](/developer-platform/llms-full.txt)

 

[GitHub](https://github.com/cloudflare/cloudflare-docs)[X.com](https://x.com/cloudflare)[YouTube](https://www.youtube.com/cloudflare)

  Select theme   DarkLightAuto

On this page

* [Overview](#_top)
* [Email DNS records](#email-dns-records) 
  + [Start disabling](#start-disabling)
  + [Lock DNS records](#lock-dns-records)
* [View DNS records](#view-dns-records)

On this page
------------

* [Overview](#_top)
* [Email DNS records](#email-dns-records) 
  + [Start disabling](#start-disabling)
  + [Lock DNS records](#lock-dns-records)
* [View DNS records](#view-dns-records)
   
 

Was this helpful?
-----------------

   

[Edit](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/setup/email-routing-dns-records.mdx)  [Issue](https://github.com/cloudflare/cloudflare-docs/issues/new/choose)

1. [Products](/products/)
2. â¦
3. [Email Routing](/email-routing/)
4. [Setup](/email-routing/setup/)
5. [DNS records](/email-routing/setup/email-routing-dns-records/)
    Page options

DNS records
===========

You can check the status of your DNS records in the **Settings** section of Email Routing. This section also allows you to troubleshoot any potential problems you might have with DNS records.

Email DNS records
-----------------

Check the status of your account's DNS records in the **Email DNS records** card:

* **Email DNS records configured** - DNS records are properly configured.
* **Email DNS records misconfigured** - There is a problem with your accounts DNS records. Select **Enable Email Routing** to [start troubleshooting problems](/email-routing/troubleshooting/).

### Start disabling

When you successfully configure Email Routing, your DNS records will be locked and the dashboard will show a **Start disabling** button in the Email DNS records card. This locked status is the recommended setting by Cloudflare. It means that the DNS records required for Email Routing to work are locked and can only be changed if you disable Email Routing on your domain.

If you need to delete Email Routing or migrate to another provider, select **Start disabling**. Refer to [Disable Email Routing](/email-routing/setup/disable-email-routing/) for more information.

### Lock DNS records

Depending on your zone configuration, you might have your DNS records unlocked. This will also be true if, for some reason, you have unlocked your DNS records. Select **Lock DNS records** to lock your DNS records and protect them from being accidentally changed or deleted.

View DNS records
----------------

Select **View DNS records** for a list of the required `MX` and sender policy framework (SPF) records Email Routing is using.

If you are having trouble with your account's DNS records, refer to the [Troubleshooting](/email-routing/troubleshooting/) section.

Was this helpful?
-----------------

[Edit page](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/setup/email-routing-dns-records.mdx)

Last updated: Aug 13, 2024

[Previous   
 Configure rules and addresses](/email-routing/setup/email-routing-addresses/)   [Next   
 Disable Email Routing](/email-routing/setup/disable-email-routing/)

* **Resources**
* [API](/api/)
* [New to Cloudflare?](/fundamentals/)
* [Products](/products/)
* [Sponsorships](/sponsorships/)
* [Open Source](https://github.com/cloudflare)

* **Support**
* [Help Center](https://support.cloudflare.com/)
* [System Status](https://www.cloudflarestatus.com/)
* [Compliance](https://www.cloudflare.com/trust-hub/compliance-resources/)
* [GDPR](https://www.cloudflare.com/trust-hub/gdpr/)

* **Company**
* [cloudflare.com](https://www.cloudflare.com/)
* [Our team](https://www.cloudflare.com/people/)
* [Careers](https://www.cloudflare.com/careers/)

* **Tools**
* [Cloudflare Radar](https://radar.cloudflare.com/)
* [Speed Test](https://speed.cloudflare.com/)
* [Is BGP Safe Yet?](https://isbgpsafeyet.com/)
* [RPKI Toolkit](https://rpki.cloudflare.com/)
* [Certificate Transparency](https://ct.cloudflare.com/)

* **Community**
* [X](https://x.com/cloudflare)
* [Discord](http://discord.cloudflare.com/)
* [YouTube](https://www.youtube.com/cloudflare)
* [GitHub](https://github.com/cloudflare/cloudflare-docs)

* 2025 Cloudflare, Inc.
* [Privacy Policy](https://www.cloudflare.com/privacypolicy/)
* [Terms of Use](https://www.cloudflare.com/website-terms/)
* [Report Security Issues](https://www.cloudflare.com/disclosure/)
* [Trademark](https://www.cloudflare.com/trademark/)
* ![privacy options](/_astro/privacyoptions.BU_YGpVA_22PXh4.svg) Cookie Settings

 

---

## https://developers.cloudflare.com/email-routing/setup/disable-email-routing/

    Disable Email Routing Â· Cloudflare Email Routing docs






  [Skip to content](#_top)

[![](/_astro/logo.p_ySeMR1.svg)  Cloudflare Docs](/) 

Search

[Docs Directory](/products/)[APIs](https://developers.cloudflare.com/api/)[SDKs](/fundamentals/api/reference/sdks/)Help

 [Log in](https://dash.cloudflare.com/)   Select theme   DarkLightAuto

        

[**Email Routing**](/email-routing/)   

* [Overview](/email-routing/)
* Get started

   
  + [Overview](/email-routing/get-started/)
  + [Enable Email Routing](/email-routing/get-started/enable-email-routing/)
  + [Test Email Routing](/email-routing/get-started/test-email-routing/)
  + [Analytics](/email-routing/get-started/email-routing-analytics/)
  + [Audit logs](/email-routing/get-started/audit-logs/)
* Setup

   
  + [Overview](/email-routing/setup/)
  + [Configure rules and addresses](/email-routing/setup/email-routing-addresses/)
  + [DNS records](/email-routing/setup/email-routing-dns-records/)
  + [Disable Email Routing](/email-routing/setup/disable-email-routing/)
  + [Configure MTA-STS](/email-routing/setup/mta-sts/)
  + [Subdomains](/email-routing/setup/subdomains/)
* Email Workers

   
  + [Overview](/email-routing/email-workers/)
  + [Enable Email Workers](/email-routing/email-workers/enable-email-workers/)
  + [Edit Email Workers](/email-routing/email-workers/edit-email-workers/)
  + [Reply to emails from Workers](/email-routing/email-workers/reply-email-workers/)
  + [Send emails from Workers](/email-routing/email-workers/send-email-workers/)
  + [Runtime API](/email-routing/email-workers/runtime-api/)
  + [Local Development Beta](/email-routing/email-workers/local-development/)
  + [Demos](/email-routing/email-workers/demos/)
* Troubleshooting

   
  + [Overview](/email-routing/troubleshooting/)
  + [DNS records](/email-routing/troubleshooting/email-routing-dns-records/)
  + [SPF records](/email-routing/troubleshooting/email-routing-spf-records/)
* [Limits](/email-routing/limits/)
* [Postmaster](/email-routing/postmaster/)
* [API reference â API](/api/resources/email_routing/subresources/addresses/methods/list/)
* LLM resources

   
  + [llms.txt](/llms.txt)
  + [prompt.txt](/workers/prompt.txt)
  + [Email Routing llms-full.txt](/email-routing/llms-full.txt)
  + [Developer Platform llms-full.txt](/developer-platform/llms-full.txt)

 

[GitHub](https://github.com/cloudflare/cloudflare-docs)[X.com](https://x.com/cloudflare)[YouTube](https://www.youtube.com/cloudflare)

  Select theme   DarkLightAuto

On this page

* [Overview](#_top)
* [Delete and disable Email Routing](#delete-and-disable-email-routing)
* [Unlock and keep DNS records](#unlock-and-keep-dns-records)

On this page
------------

* [Overview](#_top)
* [Delete and disable Email Routing](#delete-and-disable-email-routing)
* [Unlock and keep DNS records](#unlock-and-keep-dns-records)
   
 

Was this helpful?
-----------------

   

[Edit](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/setup/disable-email-routing.mdx)  [Issue](https://github.com/cloudflare/cloudflare-docs/issues/new/choose)

1. [Products](/products/)
2. â¦
3. [Email Routing](/email-routing/)
4. [Setup](/email-routing/setup/)
5. [Disable Email Routing](/email-routing/setup/disable-email-routing/)
    Page options

Disable Email Routing
=====================

Email Routing provides two options for disabling the service:

* **Delete and Disable**: This option will immediately disable Email Routing and remove its `MX` records. Your custom email addresses will stop working, and your email will not be routed to its final destination.
* **Unlock and keep DNS records**: (Advanced) This option is recommended if you plan to migrate to another provider. It allows you to add new `MX` records before disabling the service. Email Routing will stop working when you change your `MX` records.

Delete and disable Email Routing
--------------------------------

1. Log in to the [Cloudflare dashboard â](https://dash.cloudflare.com/) and select your account and domain.
2. Go to **Email** > **Email Routing** > **Settings**.
3. Select **Start disabling** > **Delete and Disable**. Email Routing will show you the list of records associated with your account that will be deleted.
4. Select **Delete records**.

Email Routing is now disabled for your account and will stop forwarding email. To enable the service again, select **Enable Email Routing** and follow the wizard.

Unlock and keep DNS records
---------------------------

1. Log in to the [Cloudflare dashboard â](https://dash.cloudflare.com/) and select your account and domain.
2. Go to **Email** > **Email Routing** > **Settings**.
3. Select **Start disabling** > **Unlock records and continue**.
4. Select **Edit records on DNS**.

You now have the option to edit your DNS records to migrate your service to another provider.

Warning

Changing your DNS records will make Email Routing stop working. If you changed your mind and want to keep Email Routing working with your account, select **Lock DNS records**.

Was this helpful?
-----------------

[Edit page](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/setup/disable-email-routing.mdx)

Last updated: Aug 13, 2024

[Previous   
 DNS records](/email-routing/setup/email-routing-dns-records/)   [Next   
 Configure MTA-STS](/email-routing/setup/mta-sts/)

* **Resources**
* [API](/api/)
* [New to Cloudflare?](/fundamentals/)
* [Products](/products/)
* [Sponsorships](/sponsorships/)
* [Open Source](https://github.com/cloudflare)

* **Support**
* [Help Center](https://support.cloudflare.com/)
* [System Status](https://www.cloudflarestatus.com/)
* [Compliance](https://www.cloudflare.com/trust-hub/compliance-resources/)
* [GDPR](https://www.cloudflare.com/trust-hub/gdpr/)

* **Company**
* [cloudflare.com](https://www.cloudflare.com/)
* [Our team](https://www.cloudflare.com/people/)
* [Careers](https://www.cloudflare.com/careers/)

* **Tools**
* [Cloudflare Radar](https://radar.cloudflare.com/)
* [Speed Test](https://speed.cloudflare.com/)
* [Is BGP Safe Yet?](https://isbgpsafeyet.com/)
* [RPKI Toolkit](https://rpki.cloudflare.com/)
* [Certificate Transparency](https://ct.cloudflare.com/)

* **Community**
* [X](https://x.com/cloudflare)
* [Discord](http://discord.cloudflare.com/)
* [YouTube](https://www.youtube.com/cloudflare)
* [GitHub](https://github.com/cloudflare/cloudflare-docs)

* 2025 Cloudflare, Inc.
* [Privacy Policy](https://www.cloudflare.com/privacypolicy/)
* [Terms of Use](https://www.cloudflare.com/website-terms/)
* [Report Security Issues](https://www.cloudflare.com/disclosure/)
* [Trademark](https://www.cloudflare.com/trademark/)
* ![privacy options](/_astro/privacyoptions.BU_YGpVA_22PXh4.svg) Cookie Settings

 

---

## https://developers.cloudflare.com/email-routing/setup/mta-sts/

    Configure MTA-STS Â· Cloudflare Email Routing docs






  [Skip to content](#_top)

[![](/_astro/logo.p_ySeMR1.svg)  Cloudflare Docs](/) 

Search

[Docs Directory](/products/)[APIs](https://developers.cloudflare.com/api/)[SDKs](/fundamentals/api/reference/sdks/)Help

 [Log in](https://dash.cloudflare.com/)   Select theme   DarkLightAuto

        

[**Email Routing**](/email-routing/)   

* [Overview](/email-routing/)
* Get started

   
  + [Overview](/email-routing/get-started/)
  + [Enable Email Routing](/email-routing/get-started/enable-email-routing/)
  + [Test Email Routing](/email-routing/get-started/test-email-routing/)
  + [Analytics](/email-routing/get-started/email-routing-analytics/)
  + [Audit logs](/email-routing/get-started/audit-logs/)
* Setup

   
  + [Overview](/email-routing/setup/)
  + [Configure rules and addresses](/email-routing/setup/email-routing-addresses/)
  + [DNS records](/email-routing/setup/email-routing-dns-records/)
  + [Disable Email Routing](/email-routing/setup/disable-email-routing/)
  + [Configure MTA-STS](/email-routing/setup/mta-sts/)
  + [Subdomains](/email-routing/setup/subdomains/)
* Email Workers

   
  + [Overview](/email-routing/email-workers/)
  + [Enable Email Workers](/email-routing/email-workers/enable-email-workers/)
  + [Edit Email Workers](/email-routing/email-workers/edit-email-workers/)
  + [Reply to emails from Workers](/email-routing/email-workers/reply-email-workers/)
  + [Send emails from Workers](/email-routing/email-workers/send-email-workers/)
  + [Runtime API](/email-routing/email-workers/runtime-api/)
  + [Local Development Beta](/email-routing/email-workers/local-development/)
  + [Demos](/email-routing/email-workers/demos/)
* Troubleshooting

   
  + [Overview](/email-routing/troubleshooting/)
  + [DNS records](/email-routing/troubleshooting/email-routing-dns-records/)
  + [SPF records](/email-routing/troubleshooting/email-routing-spf-records/)
* [Limits](/email-routing/limits/)
* [Postmaster](/email-routing/postmaster/)
* [API reference â API](/api/resources/email_routing/subresources/addresses/methods/list/)
* LLM resources

   
  + [llms.txt](/llms.txt)
  + [prompt.txt](/workers/prompt.txt)
  + [Email Routing llms-full.txt](/email-routing/llms-full.txt)
  + [Developer Platform llms-full.txt](/developer-platform/llms-full.txt)

 

[GitHub](https://github.com/cloudflare/cloudflare-docs)[X.com](https://x.com/cloudflare)[YouTube](https://www.youtube.com/cloudflare)

  Select theme   DarkLightAuto

On this page

* [Overview](#_top)

On this page
------------

* [Overview](#_top)
   
 

Was this helpful?
-----------------

   

[Edit](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/setup/mta-sts.mdx)  [Issue](https://github.com/cloudflare/cloudflare-docs/issues/new/choose)

1. [Products](/products/)
2. â¦
3. [Email Routing](/email-routing/)
4. [Setup](/email-routing/setup/)
5. [Configure MTA-STS](/email-routing/setup/mta-sts/)
    Page options

Configure MTA-STS
=================

MTA Strict Transport Security ([MTA-STS â](https://datatracker.ietf.org/doc/html/rfc8461)) was introduced by email service providers including Microsoft, Google and Yahoo as a solution to protect against downgrade and man-in-the-middle attacks in SMTP sessions, as well as solving the lack of security-first communication standards in email.

Suppose that `example.com` is your domain and uses Email Routing. Here is how you can enable MTA-STS for it.

1. Log in to the [Cloudflare dashboard â](https://dash.cloudflare.com/) and select your account and domain.
2. Go to **DNS** > **Records** and create a new CNAME record with the name `_mta-sts` that points to Cloudflareâs record `_mta-sts.mx.cloudflare.net`. Make sure to disable the proxy mode.

![MTA-STS CNAME record](/_astro/mta-sts-record.DbwO-t_X_Z1UxIwF.webp)

3. Confirm that the record was created:

Terminal window

```


dig txt _mta-sts.example.com


```

```


_mta-sts.example.com. 300 IN  CNAME _mta-sts.mx.cloudflare.net.



_mta-sts.mx.cloudflare.net. 300 IN  TXT "v=STSv1; id=20230615T153000;"


```

This tells the other end client that is trying to connect to us that we support MTA-STS.

Next you need an HTTPS endpoint at `mta-sts.example.com` to serve your policy file. This file defines the mail servers in the domain that use MTA-STS. The reason why HTTPS is used here instead of DNS is because not everyone uses DNSSEC yet, so we want to avoid another MITM attack vector.

To do this you need to deploy a Worker that allows email clients to pull Cloudflareâs Email Routing policy file using the âwell-knownâ URI convention.

4. Go to your **Account** > **Workers & Pages** and select **Create**. Pick the default "Hello World" option button, and replace the sample worker code with the following:

```


export default {



async fetch(request, env, ctx) {



return await fetch("https://mta-sts.mx.cloudflare.net/.well-known/mta-sts.txt")



},



};


```

This Worker proxies `https://mta-sts.mx.cloudflare.net/.well-known/mta-sts.txt` to your own domain.

5. After deploying it, go to the Worker configuration, then **Settings** > **Domains & Routes** > **+Add**. Type the subdomain `mta-sts.example.com`.

![MTA-STS Worker Custom Domain](/_astro/mta-sts-domain.UfZmAoBe_Z1Vf75K.webp)

You can then confirm that your policy file is working with the following:

Terminal window

```


curl https://mta-sts.example.com/.well-known/mta-sts.txt


```

```


version: STSv1



mode: enforce



mx: *.mx.cloudflare.net



max_age: 86400


```

This says that you domain `example.com` enforces MTA-STS. Capable email clients will only deliver email to this domain over a secure connection to the specified MX servers. If no secure connection can be established the email will not be delivered.

Email Routing also supports MTA-STS upstream, which greatly improves security when forwarding your Emails to service providers like Gmail, Microsoft, and others.

While enabling MTA-STS involves a few steps today, we aim to simplify things for you and automatically configure MTA-STS for your domains from the Email Routing dashboard as a future improvement.

Was this helpful?
-----------------

[Edit page](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/setup/mta-sts.mdx)

Last updated: Apr 2, 2025

[Previous   
 Disable Email Routing](/email-routing/setup/disable-email-routing/)   [Next   
 Subdomains](/email-routing/setup/subdomains/)

* **Resources**
* [API](/api/)
* [New to Cloudflare?](/fundamentals/)
* [Products](/products/)
* [Sponsorships](/sponsorships/)
* [Open Source](https://github.com/cloudflare)

* **Support**
* [Help Center](https://support.cloudflare.com/)
* [System Status](https://www.cloudflarestatus.com/)
* [Compliance](https://www.cloudflare.com/trust-hub/compliance-resources/)
* [GDPR](https://www.cloudflare.com/trust-hub/gdpr/)

* **Company**
* [cloudflare.com](https://www.cloudflare.com/)
* [Our team](https://www.cloudflare.com/people/)
* [Careers](https://www.cloudflare.com/careers/)

* **Tools**
* [Cloudflare Radar](https://radar.cloudflare.com/)
* [Speed Test](https://speed.cloudflare.com/)
* [Is BGP Safe Yet?](https://isbgpsafeyet.com/)
* [RPKI Toolkit](https://rpki.cloudflare.com/)
* [Certificate Transparency](https://ct.cloudflare.com/)

* **Community**
* [X](https://x.com/cloudflare)
* [Discord](http://discord.cloudflare.com/)
* [YouTube](https://www.youtube.com/cloudflare)
* [GitHub](https://github.com/cloudflare/cloudflare-docs)

* 2025 Cloudflare, Inc.
* [Privacy Policy](https://www.cloudflare.com/privacypolicy/)
* [Terms of Use](https://www.cloudflare.com/website-terms/)
* [Report Security Issues](https://www.cloudflare.com/disclosure/)
* [Trademark](https://www.cloudflare.com/trademark/)
* ![privacy options](/_astro/privacyoptions.BU_YGpVA_22PXh4.svg) Cookie Settings

 

---

## https://developers.cloudflare.com/email-routing/setup/subdomains/

    Subdomains Â· Cloudflare Email Routing docs






  [Skip to content](#_top)

[![](/_astro/logo.p_ySeMR1.svg)  Cloudflare Docs](/) 

Search

[Docs Directory](/products/)[APIs](https://developers.cloudflare.com/api/)[SDKs](/fundamentals/api/reference/sdks/)Help

 [Log in](https://dash.cloudflare.com/)   Select theme   DarkLightAuto

        

[**Email Routing**](/email-routing/)   

* [Overview](/email-routing/)
* Get started

   
  + [Overview](/email-routing/get-started/)
  + [Enable Email Routing](/email-routing/get-started/enable-email-routing/)
  + [Test Email Routing](/email-routing/get-started/test-email-routing/)
  + [Analytics](/email-routing/get-started/email-routing-analytics/)
  + [Audit logs](/email-routing/get-started/audit-logs/)
* Setup

   
  + [Overview](/email-routing/setup/)
  + [Configure rules and addresses](/email-routing/setup/email-routing-addresses/)
  + [DNS records](/email-routing/setup/email-routing-dns-records/)
  + [Disable Email Routing](/email-routing/setup/disable-email-routing/)
  + [Configure MTA-STS](/email-routing/setup/mta-sts/)
  + [Subdomains](/email-routing/setup/subdomains/)
* Email Workers

   
  + [Overview](/email-routing/email-workers/)
  + [Enable Email Workers](/email-routing/email-workers/enable-email-workers/)
  + [Edit Email Workers](/email-routing/email-workers/edit-email-workers/)
  + [Reply to emails from Workers](/email-routing/email-workers/reply-email-workers/)
  + [Send emails from Workers](/email-routing/email-workers/send-email-workers/)
  + [Runtime API](/email-routing/email-workers/runtime-api/)
  + [Local Development Beta](/email-routing/email-workers/local-development/)
  + [Demos](/email-routing/email-workers/demos/)
* Troubleshooting

   
  + [Overview](/email-routing/troubleshooting/)
  + [DNS records](/email-routing/troubleshooting/email-routing-dns-records/)
  + [SPF records](/email-routing/troubleshooting/email-routing-spf-records/)
* [Limits](/email-routing/limits/)
* [Postmaster](/email-routing/postmaster/)
* [API reference â API](/api/resources/email_routing/subresources/addresses/methods/list/)
* LLM resources

   
  + [llms.txt](/llms.txt)
  + [prompt.txt](/workers/prompt.txt)
  + [Email Routing llms-full.txt](/email-routing/llms-full.txt)
  + [Developer Platform llms-full.txt](/developer-platform/llms-full.txt)

 

[GitHub](https://github.com/cloudflare/cloudflare-docs)[X.com](https://x.com/cloudflare)[YouTube](https://www.youtube.com/cloudflare)

  Select theme   DarkLightAuto

On this page

* [Overview](#_top)

On this page
------------

* [Overview](#_top)
   
 

Was this helpful?
-----------------

   

[Edit](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/setup/subdomains.mdx)  [Issue](https://github.com/cloudflare/cloudflare-docs/issues/new/choose)

1. [Products](/products/)
2. â¦
3. [Email Routing](/email-routing/)
4. [Setup](/email-routing/setup/)
5. [Subdomains](/email-routing/setup/subdomains/)
    Page options

Subdomains
==========

Email Routing is a [zone-level](/fundamentals/concepts/accounts-and-zones/#zones) feature. A zone has a top-level domain (the same as the zone name) and it can have subdomains (managed under the DNS feature.) As an example, you can have the `example.com` zone, and then the `mail.example.com` and `corp.example.com` sub-domains under it.

You can use Email Routing with any subdomain of any zone in your account. Follow these steps to add Email Routing features to a new subdomain:

1. Log in to the [Cloudflare dashboard â](https://dash.cloudflare.com/) and select your account and zone.
2. Go to **Email** > **Email Routing** > **Settings**, and select **Add subdomain**.

Once the subdomain is added and the DNS records are configured, you can see it in the **Settings** list under the **Subdomains** section.

Now you can go to **Email** > **Email Routing** > **Routing rules** and create new custom addresses that will show you the option of using either the top domain of the zone or any other configured subdomain.

Was this helpful?
-----------------

[Edit page](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/setup/subdomains.mdx)

Last updated: May 29, 2025

[Previous   
 Configure MTA-STS](/email-routing/setup/mta-sts/)   [Next   
 Email Workers](/email-routing/email-workers/)

* **Resources**
* [API](/api/)
* [New to Cloudflare?](/fundamentals/)
* [Products](/products/)
* [Sponsorships](/sponsorships/)
* [Open Source](https://github.com/cloudflare)

* **Support**
* [Help Center](https://support.cloudflare.com/)
* [System Status](https://www.cloudflarestatus.com/)
* [Compliance](https://www.cloudflare.com/trust-hub/compliance-resources/)
* [GDPR](https://www.cloudflare.com/trust-hub/gdpr/)

* **Company**
* [cloudflare.com](https://www.cloudflare.com/)
* [Our team](https://www.cloudflare.com/people/)
* [Careers](https://www.cloudflare.com/careers/)

* **Tools**
* [Cloudflare Radar](https://radar.cloudflare.com/)
* [Speed Test](https://speed.cloudflare.com/)
* [Is BGP Safe Yet?](https://isbgpsafeyet.com/)
* [RPKI Toolkit](https://rpki.cloudflare.com/)
* [Certificate Transparency](https://ct.cloudflare.com/)

* **Community**
* [X](https://x.com/cloudflare)
* [Discord](http://discord.cloudflare.com/)
* [YouTube](https://www.youtube.com/cloudflare)
* [GitHub](https://github.com/cloudflare/cloudflare-docs)

* 2025 Cloudflare, Inc.
* [Privacy Policy](https://www.cloudflare.com/privacypolicy/)
* [Terms of Use](https://www.cloudflare.com/website-terms/)
* [Report Security Issues](https://www.cloudflare.com/disclosure/)
* [Trademark](https://www.cloudflare.com/trademark/)
* ![privacy options](/_astro/privacyoptions.BU_YGpVA_22PXh4.svg) Cookie Settings

 

---

## https://developers.cloudflare.com/email-routing/email-workers/

    Email Workers Â· Cloudflare Email Routing docs






  [Skip to content](#_top)

[![](/_astro/logo.p_ySeMR1.svg)  Cloudflare Docs](/) 

Search

[Docs Directory](/products/)[APIs](https://developers.cloudflare.com/api/)[SDKs](/fundamentals/api/reference/sdks/)Help

 [Log in](https://dash.cloudflare.com/)   Select theme   DarkLightAuto

        

[**Email Routing**](/email-routing/)   

* [Overview](/email-routing/)
* Get started

   
  + [Overview](/email-routing/get-started/)
  + [Enable Email Routing](/email-routing/get-started/enable-email-routing/)
  + [Test Email Routing](/email-routing/get-started/test-email-routing/)
  + [Analytics](/email-routing/get-started/email-routing-analytics/)
  + [Audit logs](/email-routing/get-started/audit-logs/)
* Setup

   
  + [Overview](/email-routing/setup/)
  + [Configure rules and addresses](/email-routing/setup/email-routing-addresses/)
  + [DNS records](/email-routing/setup/email-routing-dns-records/)
  + [Disable Email Routing](/email-routing/setup/disable-email-routing/)
  + [Configure MTA-STS](/email-routing/setup/mta-sts/)
  + [Subdomains](/email-routing/setup/subdomains/)
* Email Workers

   
  + [Overview](/email-routing/email-workers/)
  + [Enable Email Workers](/email-routing/email-workers/enable-email-workers/)
  + [Edit Email Workers](/email-routing/email-workers/edit-email-workers/)
  + [Reply to emails from Workers](/email-routing/email-workers/reply-email-workers/)
  + [Send emails from Workers](/email-routing/email-workers/send-email-workers/)
  + [Runtime API](/email-routing/email-workers/runtime-api/)
  + [Local Development Beta](/email-routing/email-workers/local-development/)
  + [Demos](/email-routing/email-workers/demos/)
* Troubleshooting

   
  + [Overview](/email-routing/troubleshooting/)
  + [DNS records](/email-routing/troubleshooting/email-routing-dns-records/)
  + [SPF records](/email-routing/troubleshooting/email-routing-spf-records/)
* [Limits](/email-routing/limits/)
* [Postmaster](/email-routing/postmaster/)
* [API reference â API](/api/resources/email_routing/subresources/addresses/methods/list/)
* LLM resources

   
  + [llms.txt](/llms.txt)
  + [prompt.txt](/workers/prompt.txt)
  + [Email Routing llms-full.txt](/email-routing/llms-full.txt)
  + [Developer Platform llms-full.txt](/developer-platform/llms-full.txt)

 

[GitHub](https://github.com/cloudflare/cloudflare-docs)[X.com](https://x.com/cloudflare)[YouTube](https://www.youtube.com/cloudflare)

  Select theme   DarkLightAuto

On this page

* [Overview](#_top)
* [How to use Email Workers](#how-to-use-email-workers)
* [Resources](#resources)

On this page
------------

* [Overview](#_top)
* [How to use Email Workers](#how-to-use-email-workers)
* [Resources](#resources)
   
 

Was this helpful?
-----------------

   

[Edit](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/email-workers/index.mdx)  [Issue](https://github.com/cloudflare/cloudflare-docs/issues/new/choose)

1. [Products](/products/)
2. â¦
3. [Email Routing](/email-routing/)
4. [Email Workers](/email-routing/email-workers/)
    Page options

Email Workers
=============

With Email Workers you can leverage the power of Cloudflare Workers to implement any logic you need to process your emails and create complex rules. These rules determine what happens when you receive an email.

Creating your own rules with Email Workers is as easy or complex as you want. You can begin using one of the starter templates that are pre-populated with code for popular use-cases. These templates allow you to create a blocklist, allowlist, or send notifications to Slack.

If you prefer, you can skip the templates and use custom code. You can, for example, create logic that only accepts messages from a specific address, and then forwards them to one or more of your verified email addresses, while also alerting you on Slack.

The following is an example of an allowlist Email Worker:

```


export default {



async email(message, env, ctx) {



const allowList = ["friend@example.com", "coworker@example.com"];



if (allowList.indexOf(message.from) == -1) {



message.setReject("Address not allowed");



} else {



await message.forward("inbox@corp");



}



},



};


```

Refer to the [Workers Languages](/workers/languages/) for more information regarding the languages you can use with Workers.

How to use Email Workers
------------------------

To use Email Routing with Email Workers there are three steps involved:

1. Creating the Email Worker.
2. Adding the logic to your Email Worker (like email addresses allowed or blocked from sending you emails).
3. Binding the Email Worker to a route. This is the email address that forwards emails to the Worker.

The route, or email address, bound to the Worker forwards emails to your Email Worker. The logic in the Worker will then decide if the email is forwarded to its final destination or dropped, and what further actions (if any) will be applied.

For example, say that you create an allowlist Email Worker and bind it to a `hello@my-company.com` route. This route will be the email address you share with the world, to make sure that only email addresses on your allowlist are forwarded to your destination address. All other emails will be dropped.

Resources
---------

* [Limits](/email-routing/limits/#email-workers-size-limits)
* [Runtime API](/email-routing/email-workers/runtime-api/)
* [Local development](/email-routing/email-workers/local-development/)

Was this helpful?
-----------------

[Edit page](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/email-workers/index.mdx)

Last updated: May 5, 2025

[Previous   
 Subdomains](/email-routing/setup/subdomains/)   [Next   
 Enable Email Workers](/email-routing/email-workers/enable-email-workers/)

* **Resources**
* [API](/api/)
* [New to Cloudflare?](/fundamentals/)
* [Products](/products/)
* [Sponsorships](/sponsorships/)
* [Open Source](https://github.com/cloudflare)

* **Support**
* [Help Center](https://support.cloudflare.com/)
* [System Status](https://www.cloudflarestatus.com/)
* [Compliance](https://www.cloudflare.com/trust-hub/compliance-resources/)
* [GDPR](https://www.cloudflare.com/trust-hub/gdpr/)

* **Company**
* [cloudflare.com](https://www.cloudflare.com/)
* [Our team](https://www.cloudflare.com/people/)
* [Careers](https://www.cloudflare.com/careers/)

* **Tools**
* [Cloudflare Radar](https://radar.cloudflare.com/)
* [Speed Test](https://speed.cloudflare.com/)
* [Is BGP Safe Yet?](https://isbgpsafeyet.com/)
* [RPKI Toolkit](https://rpki.cloudflare.com/)
* [Certificate Transparency](https://ct.cloudflare.com/)

* **Community**
* [X](https://x.com/cloudflare)
* [Discord](http://discord.cloudflare.com/)
* [YouTube](https://www.youtube.com/cloudflare)
* [GitHub](https://github.com/cloudflare/cloudflare-docs)

* 2025 Cloudflare, Inc.
* [Privacy Policy](https://www.cloudflare.com/privacypolicy/)
* [Terms of Use](https://www.cloudflare.com/website-terms/)
* [Report Security Issues](https://www.cloudflare.com/disclosure/)
* [Trademark](https://www.cloudflare.com/trademark/)
* ![privacy options](/_astro/privacyoptions.BU_YGpVA_22PXh4.svg) Cookie Settings

 

---

## https://developers.cloudflare.com/email-routing/email-workers/enable-email-workers/

    Enable Email Workers Â· Cloudflare Email Routing docs






  [Skip to content](#_top)

[![](/_astro/logo.p_ySeMR1.svg)  Cloudflare Docs](/) 

Search

[Docs Directory](/products/)[APIs](https://developers.cloudflare.com/api/)[SDKs](/fundamentals/api/reference/sdks/)Help

 [Log in](https://dash.cloudflare.com/)   Select theme   DarkLightAuto

        

[**Email Routing**](/email-routing/)   

* [Overview](/email-routing/)
* Get started

   
  + [Overview](/email-routing/get-started/)
  + [Enable Email Routing](/email-routing/get-started/enable-email-routing/)
  + [Test Email Routing](/email-routing/get-started/test-email-routing/)
  + [Analytics](/email-routing/get-started/email-routing-analytics/)
  + [Audit logs](/email-routing/get-started/audit-logs/)
* Setup

   
  + [Overview](/email-routing/setup/)
  + [Configure rules and addresses](/email-routing/setup/email-routing-addresses/)
  + [DNS records](/email-routing/setup/email-routing-dns-records/)
  + [Disable Email Routing](/email-routing/setup/disable-email-routing/)
  + [Configure MTA-STS](/email-routing/setup/mta-sts/)
  + [Subdomains](/email-routing/setup/subdomains/)
* Email Workers

   
  + [Overview](/email-routing/email-workers/)
  + [Enable Email Workers](/email-routing/email-workers/enable-email-workers/)
  + [Edit Email Workers](/email-routing/email-workers/edit-email-workers/)
  + [Reply to emails from Workers](/email-routing/email-workers/reply-email-workers/)
  + [Send emails from Workers](/email-routing/email-workers/send-email-workers/)
  + [Runtime API](/email-routing/email-workers/runtime-api/)
  + [Local Development Beta](/email-routing/email-workers/local-development/)
  + [Demos](/email-routing/email-workers/demos/)
* Troubleshooting

   
  + [Overview](/email-routing/troubleshooting/)
  + [DNS records](/email-routing/troubleshooting/email-routing-dns-records/)
  + [SPF records](/email-routing/troubleshooting/email-routing-spf-records/)
* [Limits](/email-routing/limits/)
* [Postmaster](/email-routing/postmaster/)
* [API reference â API](/api/resources/email_routing/subresources/addresses/methods/list/)
* LLM resources

   
  + [llms.txt](/llms.txt)
  + [prompt.txt](/workers/prompt.txt)
  + [Email Routing llms-full.txt](/email-routing/llms-full.txt)
  + [Developer Platform llms-full.txt](/developer-platform/llms-full.txt)

 

[GitHub](https://github.com/cloudflare/cloudflare-docs)[X.com](https://x.com/cloudflare)[YouTube](https://www.youtube.com/cloudflare)

  Select theme   DarkLightAuto

On this page

* [Overview](#_top)

On this page
------------

* [Overview](#_top)
   
 

Was this helpful?
-----------------

   

[Edit](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/email-workers/enable-email-workers.mdx)  [Issue](https://github.com/cloudflare/cloudflare-docs/issues/new/choose)

1. [Products](/products/)
2. â¦
3. [Email Routing](/email-routing/)
4. [Email Workers](/email-routing/email-workers/)
5. [Enable Email Workers](/email-routing/email-workers/enable-email-workers/)
    Page options

Enable Email Workers
====================

Follow these steps to enable and add your first Email Worker. If you have never used Cloudflare Workers before, Cloudflare will create a subdomain for you, and assign you to the Workers [free pricing plan](/workers/platform/pricing/).

1. Log in to the [Cloudflare dashboard â](https://dash.cloudflare.com/) and select your account and domain.
2. Go to **Email** > **Email Routing** > **Email Workers**.
3. Select **Get started**.

4. (Optional) Enter a descriptive Email Worker name in **Create a worker name**.
5. In **Select a starter**, select the starter template that best suits your needs. You can also start from scratch and build your own Email Worker with **Create my own**. After choosing your template, select **Create**.
6. Now, configure your code on the left side of the screen. For example, if you are creating an Email Worker from the Allowlist template:

   1. In `const allow = ["friend@example.com", "coworker@example.com"];` replace the email examples with the addresses you want to allow emails from.
   2. In `await message.forward("inbox@corp");` replace the email address example with the address where emails should be forwarded to.
7. (Optional) You can test your logic on the right side of the screen. In the **From** field, enter either an email address from your approved senders list or one that is not on the approved list. When you select **Trigger email event** you should see a message telling you if the email address is allowed or rejected.
8. Select **Save and deploy** to save your Email Worker when you are finished.
9. Select the arrow next to the name of your Email Worker to go back to the main screen.
10. Find the Email Worker you have just created, and select **Create route**. This binds the Email Worker to a route (or email address) you can share. All emails received in this route will be forwarded to and processed by the Email Worker.

Note

You have to create a new route to use with the Email Worker you created. You can have more than one route bound to the same Email Worker.

12. Select **Save** to finish setting up your Email Worker.

You have successfully created your Email Worker. In the Email Workerâs card, select the **route** field to expand it and check the routes associated with the Worker.

Was this helpful?
-----------------

[Edit page](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/email-workers/enable-email-workers.mdx)

Last updated: Aug 13, 2024

[Previous   
 Email Workers](/email-routing/email-workers/)   [Next   
 Edit Email Workers](/email-routing/email-workers/edit-email-workers/)

* **Resources**
* [API](/api/)
* [New to Cloudflare?](/fundamentals/)
* [Products](/products/)
* [Sponsorships](/sponsorships/)
* [Open Source](https://github.com/cloudflare)

* **Support**
* [Help Center](https://support.cloudflare.com/)
* [System Status](https://www.cloudflarestatus.com/)
* [Compliance](https://www.cloudflare.com/trust-hub/compliance-resources/)
* [GDPR](https://www.cloudflare.com/trust-hub/gdpr/)

* **Company**
* [cloudflare.com](https://www.cloudflare.com/)
* [Our team](https://www.cloudflare.com/people/)
* [Careers](https://www.cloudflare.com/careers/)

* **Tools**
* [Cloudflare Radar](https://radar.cloudflare.com/)
* [Speed Test](https://speed.cloudflare.com/)
* [Is BGP Safe Yet?](https://isbgpsafeyet.com/)
* [RPKI Toolkit](https://rpki.cloudflare.com/)
* [Certificate Transparency](https://ct.cloudflare.com/)

* **Community**
* [X](https://x.com/cloudflare)
* [Discord](http://discord.cloudflare.com/)
* [YouTube](https://www.youtube.com/cloudflare)
* [GitHub](https://github.com/cloudflare/cloudflare-docs)

* 2025 Cloudflare, Inc.
* [Privacy Policy](https://www.cloudflare.com/privacypolicy/)
* [Terms of Use](https://www.cloudflare.com/website-terms/)
* [Report Security Issues](https://www.cloudflare.com/disclosure/)
* [Trademark](https://www.cloudflare.com/trademark/)
* ![privacy options](/_astro/privacyoptions.BU_YGpVA_22PXh4.svg) Cookie Settings

 

---

## https://developers.cloudflare.com/email-routing/email-workers/edit-email-workers/

    Edit Email Workers Â· Cloudflare Email Routing docs






  [Skip to content](#_top)

[![](/_astro/logo.p_ySeMR1.svg)  Cloudflare Docs](/) 

Search

[Docs Directory](/products/)[APIs](https://developers.cloudflare.com/api/)[SDKs](/fundamentals/api/reference/sdks/)Help

 [Log in](https://dash.cloudflare.com/)   Select theme   DarkLightAuto

        

[**Email Routing**](/email-routing/)   

* [Overview](/email-routing/)
* Get started

   
  + [Overview](/email-routing/get-started/)
  + [Enable Email Routing](/email-routing/get-started/enable-email-routing/)
  + [Test Email Routing](/email-routing/get-started/test-email-routing/)
  + [Analytics](/email-routing/get-started/email-routing-analytics/)
  + [Audit logs](/email-routing/get-started/audit-logs/)
* Setup

   
  + [Overview](/email-routing/setup/)
  + [Configure rules and addresses](/email-routing/setup/email-routing-addresses/)
  + [DNS records](/email-routing/setup/email-routing-dns-records/)
  + [Disable Email Routing](/email-routing/setup/disable-email-routing/)
  + [Configure MTA-STS](/email-routing/setup/mta-sts/)
  + [Subdomains](/email-routing/setup/subdomains/)
* Email Workers

   
  + [Overview](/email-routing/email-workers/)
  + [Enable Email Workers](/email-routing/email-workers/enable-email-workers/)
  + [Edit Email Workers](/email-routing/email-workers/edit-email-workers/)
  + [Reply to emails from Workers](/email-routing/email-workers/reply-email-workers/)
  + [Send emails from Workers](/email-routing/email-workers/send-email-workers/)
  + [Runtime API](/email-routing/email-workers/runtime-api/)
  + [Local Development Beta](/email-routing/email-workers/local-development/)
  + [Demos](/email-routing/email-workers/demos/)
* Troubleshooting

   
  + [Overview](/email-routing/troubleshooting/)
  + [DNS records](/email-routing/troubleshooting/email-routing-dns-records/)
  + [SPF records](/email-routing/troubleshooting/email-routing-spf-records/)
* [Limits](/email-routing/limits/)
* [Postmaster](/email-routing/postmaster/)
* [API reference â API](/api/resources/email_routing/subresources/addresses/methods/list/)
* LLM resources

   
  + [llms.txt](/llms.txt)
  + [prompt.txt](/workers/prompt.txt)
  + [Email Routing llms-full.txt](/email-routing/llms-full.txt)
  + [Developer Platform llms-full.txt](/developer-platform/llms-full.txt)

 

[GitHub](https://github.com/cloudflare/cloudflare-docs)[X.com](https://x.com/cloudflare)[YouTube](https://www.youtube.com/cloudflare)

  Select theme   DarkLightAuto

On this page

* [Overview](#_top)
* [Add an Email worker](#add-an-email-worker)
* [Edit an Email Worker](#edit-an-email-worker)
* [Rename Email Worker](#rename-email-worker)
* [Edit route](#edit-route)
* [Delete an Email Worker](#delete-an-email-worker)

On this page
------------

* [Overview](#_top)
* [Add an Email worker](#add-an-email-worker)
* [Edit an Email Worker](#edit-an-email-worker)
* [Rename Email Worker](#rename-email-worker)
* [Edit route](#edit-route)
* [Delete an Email Worker](#delete-an-email-worker)
   
 

Was this helpful?
-----------------

   

[Edit](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/email-workers/edit-email-workers.mdx)  [Issue](https://github.com/cloudflare/cloudflare-docs/issues/new/choose)

1. [Products](/products/)
2. â¦
3. [Email Routing](/email-routing/)
4. [Email Workers](/email-routing/email-workers/)
5. [Edit Email Workers](/email-routing/email-workers/edit-email-workers/)
    Page options

Edit Email Workers
==================

Adding or editing Email Workers is straightforward. You can rename, delete or edit Email Workers, as well as change the routes bound to a specific Email Worker.

Add an Email worker
-------------------

1. Log in to the [Cloudflare dashboard â](https://dash.cloudflare.com/) and select your account and domain.
2. Go to **Email** > **Email Routing** > **Email Workers**.
3. Select **Create**.

4. (Optional) Enter a descriptive Email Worker name in **Create a worker name**.
5. In **Select a starter**, select the starter template that best suits your needs. You can also start from scratch and build your own Email Worker with **Create my own**. After choosing your template, select **Create**.
6. Now, configure your code on the left side of the screen. For example, if you are creating an Email Worker from the Allowlist template:

   1. In `const allow = ["friend@example.com", "coworker@example.com"];` replace the email examples with the addresses you want to allow emails from.
   2. In `await message.forward("inbox@corp");` replace the email address example with the address where emails should be forwarded to.
7. (Optional) You can test your logic on the right side of the screen. In the **From** field, enter either an email address from your approved senders list or one that is not on the approved list. When you select **Trigger email event** you should see a message telling you if the email address is allowed or rejected.
8. Select **Save and deploy** to save your Email Worker when you are finished.
9. Select the arrow next to the name of your Email Worker to go back to the main screen.
10. Find the Email Worker you have just created, and select **Create route**. This binds the Email Worker to a route (or email address) you can share. All emails received in this route will be forwarded to and processed by the Email Worker.

Note

You have to create a new route to use with the Email Worker you created. You can have more than one route bound to the same Email Worker.

12. Select **Save** to finish setting up your Email Worker.

You have successfully created your Email Worker. In the Email Workerâs card, select the **route** field to expand it and check the routes associated with the Worker.

Edit an Email Worker
--------------------

1. Log in to the [Cloudflare dashboard â](https://dash.cloudflare.com/) and select your account and domain.
2. Go to **Email** > **Email Routing** > **Email Workers**.
3. Find the Email Worker you want to rename, and select the three-dot button next to it.
4. Select **Code editor**.
5. Make the appropriate changes to your code.
6. Select **Save and deploy** when you are finished editing.

Rename Email Worker
-------------------

When you rename an Email Worker, you will lose the route that was previously bound to it. You will need to configure the route again after renaming the Email Worker.

1. Log in to the [Cloudflare dashboard â](https://dash.cloudflare.com/) and select your account and domain.
2. Go to **Email** > **Email Routing** > **Email workers**.
3. Find the Email Worker you want to rename, and select the three-dot button next to it.
4. From the drop-down menu, select **Manage Worker**.
5. Select **Manage Service** > **Rename service**, and fill in the new Email Workerâs name.
6. Select **Continue** > **Move**.
7. Acknowledge the warning and select **Finish**.
8. Now, go back to **Email** > **Email Routing**.
9. In **Routes** find the custom address you previously had associated with your Email Worker, and select **Edit**.
10. In the **Destination** drop-down menu, select your renamed Email Worker.
11. Select **Save**.

Edit route
----------

The following steps show how to change a route associated with an Email Worker.

1. Log in to the [Cloudflare dashboard â](https://dash.cloudflare.com/) and select your account and domain.
2. Go to **Email** > **Email Routing** > **Email workers**.
3. Find the Email Worker you want to change the associated route, and select **route** on its card.
4. Select **Edit** to make the required changes.
5. Select **Save** to finish.

Delete an Email Worker
----------------------

1. Log in to the [Cloudflare dashboard â](https://dash.cloudflare.com/) and select your account and domain.
2. Go to **Email** > **Email Routing** > **Email workers**.
3. Find the Email Worker you want to delete, and select the three-dot button next to it.
4. From the drop-down menu, select **Manage Worker**.
5. Select **Manage Service** > **Delete**.
6. Type the name of the Email Worker to confirm you want to delete it, and select **Delete**.

Was this helpful?
-----------------

[Edit page](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/email-workers/edit-email-workers.mdx)

Last updated: Aug 13, 2024

[Previous   
 Enable Email Workers](/email-routing/email-workers/enable-email-workers/)   [Next   
 Reply to emails from Workers](/email-routing/email-workers/reply-email-workers/)

* **Resources**
* [API](/api/)
* [New to Cloudflare?](/fundamentals/)
* [Products](/products/)
* [Sponsorships](/sponsorships/)
* [Open Source](https://github.com/cloudflare)

* **Support**
* [Help Center](https://support.cloudflare.com/)
* [System Status](https://www.cloudflarestatus.com/)
* [Compliance](https://www.cloudflare.com/trust-hub/compliance-resources/)
* [GDPR](https://www.cloudflare.com/trust-hub/gdpr/)

* **Company**
* [cloudflare.com](https://www.cloudflare.com/)
* [Our team](https://www.cloudflare.com/people/)
* [Careers](https://www.cloudflare.com/careers/)

* **Tools**
* [Cloudflare Radar](https://radar.cloudflare.com/)
* [Speed Test](https://speed.cloudflare.com/)
* [Is BGP Safe Yet?](https://isbgpsafeyet.com/)
* [RPKI Toolkit](https://rpki.cloudflare.com/)
* [Certificate Transparency](https://ct.cloudflare.com/)

* **Community**
* [X](https://x.com/cloudflare)
* [Discord](http://discord.cloudflare.com/)
* [YouTube](https://www.youtube.com/cloudflare)
* [GitHub](https://github.com/cloudflare/cloudflare-docs)

* 2025 Cloudflare, Inc.
* [Privacy Policy](https://www.cloudflare.com/privacypolicy/)
* [Terms of Use](https://www.cloudflare.com/website-terms/)
* [Report Security Issues](https://www.cloudflare.com/disclosure/)
* [Trademark](https://www.cloudflare.com/trademark/)
* ![privacy options](/_astro/privacyoptions.BU_YGpVA_22PXh4.svg) Cookie Settings

 

---

## https://developers.cloudflare.com/email-routing/email-workers/reply-email-workers/

    Reply to emails from Workers Â· Cloudflare Email Routing docs






  [Skip to content](#_top)

[![](/_astro/logo.p_ySeMR1.svg)  Cloudflare Docs](/) 

Search

[Docs Directory](/products/)[APIs](https://developers.cloudflare.com/api/)[SDKs](/fundamentals/api/reference/sdks/)Help

 [Log in](https://dash.cloudflare.com/)   Select theme   DarkLightAuto

        

[**Email Routing**](/email-routing/)   

* [Overview](/email-routing/)
* Get started

   
  + [Overview](/email-routing/get-started/)
  + [Enable Email Routing](/email-routing/get-started/enable-email-routing/)
  + [Test Email Routing](/email-routing/get-started/test-email-routing/)
  + [Analytics](/email-routing/get-started/email-routing-analytics/)
  + [Audit logs](/email-routing/get-started/audit-logs/)
* Setup

   
  + [Overview](/email-routing/setup/)
  + [Configure rules and addresses](/email-routing/setup/email-routing-addresses/)
  + [DNS records](/email-routing/setup/email-routing-dns-records/)
  + [Disable Email Routing](/email-routing/setup/disable-email-routing/)
  + [Configure MTA-STS](/email-routing/setup/mta-sts/)
  + [Subdomains](/email-routing/setup/subdomains/)
* Email Workers

   
  + [Overview](/email-routing/email-workers/)
  + [Enable Email Workers](/email-routing/email-workers/enable-email-workers/)
  + [Edit Email Workers](/email-routing/email-workers/edit-email-workers/)
  + [Reply to emails from Workers](/email-routing/email-workers/reply-email-workers/)
  + [Send emails from Workers](/email-routing/email-workers/send-email-workers/)
  + [Runtime API](/email-routing/email-workers/runtime-api/)
  + [Local Development Beta](/email-routing/email-workers/local-development/)
  + [Demos](/email-routing/email-workers/demos/)
* Troubleshooting

   
  + [Overview](/email-routing/troubleshooting/)
  + [DNS records](/email-routing/troubleshooting/email-routing-dns-records/)
  + [SPF records](/email-routing/troubleshooting/email-routing-spf-records/)
* [Limits](/email-routing/limits/)
* [Postmaster](/email-routing/postmaster/)
* [API reference â API](/api/resources/email_routing/subresources/addresses/methods/list/)
* LLM resources

   
  + [llms.txt](/llms.txt)
  + [prompt.txt](/workers/prompt.txt)
  + [Email Routing llms-full.txt](/email-routing/llms-full.txt)
  + [Developer Platform llms-full.txt](/developer-platform/llms-full.txt)

 

[GitHub](https://github.com/cloudflare/cloudflare-docs)[X.com](https://x.com/cloudflare)[YouTube](https://www.youtube.com/cloudflare)

  Select theme   DarkLightAuto

On this page

* [Overview](#_top)

On this page
------------

* [Overview](#_top)
   
 

Was this helpful?
-----------------

   

[Edit](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/email-workers/reply-email-workers.mdx)  [Issue](https://github.com/cloudflare/cloudflare-docs/issues/new/choose)

1. [Products](/products/)
2. â¦
3. [Email Routing](/email-routing/)
4. [Email Workers](/email-routing/email-workers/)
5. [Reply to emails from Workers](/email-routing/email-workers/reply-email-workers/)
    Page options

Reply to emails from Workers
============================

You can reply to incoming emails with another new message and implement smart auto-responders programmatically, adding any content and context in the main body of the message. Think of a customer support email automatically generating a ticket and returning the link to the sender, an out-of-office reply with instructions when you are on vacation, or a detailed explanation of why you rejected an email.

Reply to emails is a new method of the [`EmailMessage` object](/email-routing/email-workers/runtime-api/#emailmessage-definition) in the Runtime API. Here is how it works:

```


import { EmailMessage } from "cloudflare:email";



import { createMimeMessage } from "mimetext";



export default {



async email(message, env, ctx) {



const ticket = createTicket(message);



const msg = createMimeMessage();



msg.setHeader("In-Reply-To", message.headers.get("Message-ID"));



msg.setSender({ name: "Thank you for your contact", addr: "<SENDER>@example.com" });



msg.setRecipient(message.from);



msg.setSubject("Email Routing Auto-reply");



msg.addMessage({



contentType: 'text/plain',



data: `We got your message, your ticket number is ${ ticket.id }`



});



const replyMessage = new EmailMessage(



"<SENDER>@example.com",



message.from,



msg.asRaw()



);



await message.reply(replyMessage);



}



}


```

To mitigate security risks and abuse, replying to incoming emails has a few requirements and limits:

* The incoming email has to have valid [DMARC â](https://www.cloudflare.com/learning/dns/dns-records/dns-dmarc-record/).
* The email can only be replied to once in the same `EmailMessage` event.
* The recipient in the reply must match the incoming sender.
* The outgoing sender domain must match the same domain that received the email.
* Every time an email passes through Email Routing or another MTA, an entry is added to the `References` list. We stop accepting replies to emails with more than 100 `References` entries to prevent abuse or accidental loops.

If these and other internal conditions are not met, `reply()` will fail with an exception. Otherwise, you can freely compose your reply message, send it back to the original sender, and receive subsequent replies multiple times.

Was this helpful?
-----------------

[Edit page](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/email-workers/reply-email-workers.mdx)

Last updated: Mar 12, 2025

[Previous   
 Edit Email Workers](/email-routing/email-workers/edit-email-workers/)   [Next   
 Send emails from Workers](/email-routing/email-workers/send-email-workers/)

* **Resources**
* [API](/api/)
* [New to Cloudflare?](/fundamentals/)
* [Products](/products/)
* [Sponsorships](/sponsorships/)
* [Open Source](https://github.com/cloudflare)

* **Support**
* [Help Center](https://support.cloudflare.com/)
* [System Status](https://www.cloudflarestatus.com/)
* [Compliance](https://www.cloudflare.com/trust-hub/compliance-resources/)
* [GDPR](https://www.cloudflare.com/trust-hub/gdpr/)

* **Company**
* [cloudflare.com](https://www.cloudflare.com/)
* [Our team](https://www.cloudflare.com/people/)
* [Careers](https://www.cloudflare.com/careers/)

* **Tools**
* [Cloudflare Radar](https://radar.cloudflare.com/)
* [Speed Test](https://speed.cloudflare.com/)
* [Is BGP Safe Yet?](https://isbgpsafeyet.com/)
* [RPKI Toolkit](https://rpki.cloudflare.com/)
* [Certificate Transparency](https://ct.cloudflare.com/)

* **Community**
* [X](https://x.com/cloudflare)
* [Discord](http://discord.cloudflare.com/)
* [YouTube](https://www.youtube.com/cloudflare)
* [GitHub](https://github.com/cloudflare/cloudflare-docs)

* 2025 Cloudflare, Inc.
* [Privacy Policy](https://www.cloudflare.com/privacypolicy/)
* [Terms of Use](https://www.cloudflare.com/website-terms/)
* [Report Security Issues](https://www.cloudflare.com/disclosure/)
* [Trademark](https://www.cloudflare.com/trademark/)
* ![privacy options](/_astro/privacyoptions.BU_YGpVA_22PXh4.svg) Cookie Settings

 

---

## https://developers.cloudflare.com/email-routing/email-workers/send-email-workers/

    Send emails from Workers Â· Cloudflare Email Routing docs






  [Skip to content](#_top)

[![](/_astro/logo.p_ySeMR1.svg)  Cloudflare Docs](/) 

Search

[Docs Directory](/products/)[APIs](https://developers.cloudflare.com/api/)[SDKs](/fundamentals/api/reference/sdks/)Help

 [Log in](https://dash.cloudflare.com/)   Select theme   DarkLightAuto

        

[**Email Routing**](/email-routing/)   

* [Overview](/email-routing/)
* Get started

   
  + [Overview](/email-routing/get-started/)
  + [Enable Email Routing](/email-routing/get-started/enable-email-routing/)
  + [Test Email Routing](/email-routing/get-started/test-email-routing/)
  + [Analytics](/email-routing/get-started/email-routing-analytics/)
  + [Audit logs](/email-routing/get-started/audit-logs/)
* Setup

   
  + [Overview](/email-routing/setup/)
  + [Configure rules and addresses](/email-routing/setup/email-routing-addresses/)
  + [DNS records](/email-routing/setup/email-routing-dns-records/)
  + [Disable Email Routing](/email-routing/setup/disable-email-routing/)
  + [Configure MTA-STS](/email-routing/setup/mta-sts/)
  + [Subdomains](/email-routing/setup/subdomains/)
* Email Workers

   
  + [Overview](/email-routing/email-workers/)
  + [Enable Email Workers](/email-routing/email-workers/enable-email-workers/)
  + [Edit Email Workers](/email-routing/email-workers/edit-email-workers/)
  + [Reply to emails from Workers](/email-routing/email-workers/reply-email-workers/)
  + [Send emails from Workers](/email-routing/email-workers/send-email-workers/)
  + [Runtime API](/email-routing/email-workers/runtime-api/)
  + [Local Development Beta](/email-routing/email-workers/local-development/)
  + [Demos](/email-routing/email-workers/demos/)
* Troubleshooting

   
  + [Overview](/email-routing/troubleshooting/)
  + [DNS records](/email-routing/troubleshooting/email-routing-dns-records/)
  + [SPF records](/email-routing/troubleshooting/email-routing-spf-records/)
* [Limits](/email-routing/limits/)
* [Postmaster](/email-routing/postmaster/)
* [API reference â API](/api/resources/email_routing/subresources/addresses/methods/list/)
* LLM resources

   
  + [llms.txt](/llms.txt)
  + [prompt.txt](/workers/prompt.txt)
  + [Email Routing llms-full.txt](/email-routing/llms-full.txt)
  + [Developer Platform llms-full.txt](/developer-platform/llms-full.txt)

 

[GitHub](https://github.com/cloudflare/cloudflare-docs)[X.com](https://x.com/cloudflare)[YouTube](https://www.youtube.com/cloudflare)

  Select theme   DarkLightAuto

On this page

* [Overview](#_top)
* [Types of bindings](#types-of-bindings)
* [Example Worker](#example-worker)

On this page
------------

* [Overview](#_top)
* [Types of bindings](#types-of-bindings)
* [Example Worker](#example-worker)
   
 

Was this helpful?
-----------------

   

[Edit](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/email-workers/send-email-workers.mdx)  [Issue](https://github.com/cloudflare/cloudflare-docs/issues/new/choose)

1. [Products](/products/)
2. â¦
3. [Email Routing](/email-routing/)
4. [Email Workers](/email-routing/email-workers/)
5. [Send emails from Workers](/email-routing/email-workers/send-email-workers/)
    Page options

Send emails from Workers
========================

You can send an email about your Worker's activity from your Worker to an email address verified on [Email Routing](/email-routing/setup/email-routing-addresses/#destination-addresses). This is useful for when you want to know about certain types of events being triggered, for example.

Before you can bind an email address to your Worker, you need to [enable Email Routing](/email-routing/get-started/) and have at least one [verified email address](/email-routing/setup/email-routing-addresses/#destination-addresses). Then, create a new binding in the Wrangler configuration file:

* [wrangler.jsonc](#tab-panel-1133)
* [wrangler.toml](#tab-panel-1134)

```


{



"send_email": [



{



"name": "<NAME_FOR_BINDING>",



"destination_address": "<YOUR_EMAIL>@example.com"



}



]



}


```

```


send_email = [



{name = "<NAME_FOR_BINDING>", destination_address = "<YOUR_EMAIL>@example.com"},



]


```

  

Types of bindings
-----------------

There are three types of bindings:

* **No attribute defined**: When you do not define an attribute, the binding has no restrictions in place. You can use it to send emails to any verified email address [through Email Routing](/email-routing/setup/email-routing-addresses/#destination-addresses).
* **`destination_address`**: When you define the `destination_address` attribute, you create a targeted binding. This means you can only send emails to the chosen email address. For example, `{type = "send_email", name = "<NAME_FOR_BINDING>", destination_address = "<YOUR_EMAIL>@example.com"}`.   
   For this particular binding, when you call the `send_email` function you can pass `null` or `undefined` to your Worker and it will assume the email address specified in the binding.
* **`allowed_destination_addresses`**: When you specify this attribute, you create an allowlist, and can send emails to any email address on the list.

You can add one or more types of bindings to your Wrangler file. However, each attribute must be on its own line:

* [wrangler.jsonc](#tab-panel-1135)
* [wrangler.toml](#tab-panel-1136)

```


{



"send_email": [



{



"name": "<NAME_FOR_BINDING1>"



},



{



"name": "<NAME_FOR_BINDING2>",



"destination_address": "<YOUR_EMAIL>@example.com"



},



{



"name": "<NAME_FOR_BINDING3>",



"allowed_destination_addresses": [



"<YOUR_EMAIL>@example.com",



"<YOUR_EMAIL2>@example.com"



]



}



]



}


```

```


send_email = [



{name = "<NAME_FOR_BINDING1>"},



{name = "<NAME_FOR_BINDING2>", destination_address = "<YOUR_EMAIL>@example.com"},



{name = "<NAME_FOR_BINDING3>", allowed_destination_addresses = ["<YOUR_EMAIL>@example.com", "<YOUR_EMAIL2>@example.com"]},



]


```

 

Example Worker
--------------

Refer to the example below to learn how to construct a Worker capable of sending emails. This example uses [MIMEText â](https://www.npmjs.com/package/mimetext):

Note

The sender has to be an email from the domain where you have Email Routing active.

```


import { EmailMessage } from "cloudflare:email";



import { createMimeMessage } from "mimetext";



export default {



async fetch(request, env) {



const msg = createMimeMessage();



msg.setSender({ name: "GPT-4", addr: "<SENDER>@example.com" });



msg.setRecipient("<RECIPIENT>@example.com");



msg.setSubject("An email generated in a worker");



msg.addMessage({



contentType: 'text/plain',



data: `Congratulations, you just sent an email from a worker.`



});



var message = new EmailMessage(



"<SENDER>@example.com",



"<RECIPIENT>@example.com",



msg.asRaw()



);



try {



await env.SEB.send(message);



} catch (e) {



return new Response(e.message);



}



return new Response("Hello Send Email World!");



},



};


```

Was this helpful?
-----------------

[Edit page](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/email-workers/send-email-workers.mdx)

Last updated: Feb 12, 2025

[Previous   
 Reply to emails from Workers](/email-routing/email-workers/reply-email-workers/)   [Next   
 Runtime API](/email-routing/email-workers/runtime-api/)

* **Resources**
* [API](/api/)
* [New to Cloudflare?](/fundamentals/)
* [Products](/products/)
* [Sponsorships](/sponsorships/)
* [Open Source](https://github.com/cloudflare)

* **Support**
* [Help Center](https://support.cloudflare.com/)
* [System Status](https://www.cloudflarestatus.com/)
* [Compliance](https://www.cloudflare.com/trust-hub/compliance-resources/)
* [GDPR](https://www.cloudflare.com/trust-hub/gdpr/)

* **Company**
* [cloudflare.com](https://www.cloudflare.com/)
* [Our team](https://www.cloudflare.com/people/)
* [Careers](https://www.cloudflare.com/careers/)

* **Tools**
* [Cloudflare Radar](https://radar.cloudflare.com/)
* [Speed Test](https://speed.cloudflare.com/)
* [Is BGP Safe Yet?](https://isbgpsafeyet.com/)
* [RPKI Toolkit](https://rpki.cloudflare.com/)
* [Certificate Transparency](https://ct.cloudflare.com/)

* **Community**
* [X](https://x.com/cloudflare)
* [Discord](http://discord.cloudflare.com/)
* [YouTube](https://www.youtube.com/cloudflare)
* [GitHub](https://github.com/cloudflare/cloudflare-docs)

* 2025 Cloudflare, Inc.
* [Privacy Policy](https://www.cloudflare.com/privacypolicy/)
* [Terms of Use](https://www.cloudflare.com/website-terms/)
* [Report Security Issues](https://www.cloudflare.com/disclosure/)
* [Trademark](https://www.cloudflare.com/trademark/)
* ![privacy options](/_astro/privacyoptions.BU_YGpVA_22PXh4.svg) Cookie Settings

 

---

## https://developers.cloudflare.com/email-routing/email-workers/runtime-api/

    Runtime API Â· Cloudflare Email Routing docs






  [Skip to content](#_top)

[![](/_astro/logo.p_ySeMR1.svg)  Cloudflare Docs](/) 

Search

[Docs Directory](/products/)[APIs](https://developers.cloudflare.com/api/)[SDKs](/fundamentals/api/reference/sdks/)Help

 [Log in](https://dash.cloudflare.com/)   Select theme   DarkLightAuto

        

[**Email Routing**](/email-routing/)   

* [Overview](/email-routing/)
* Get started

   
  + [Overview](/email-routing/get-started/)
  + [Enable Email Routing](/email-routing/get-started/enable-email-routing/)
  + [Test Email Routing](/email-routing/get-started/test-email-routing/)
  + [Analytics](/email-routing/get-started/email-routing-analytics/)
  + [Audit logs](/email-routing/get-started/audit-logs/)
* Setup

   
  + [Overview](/email-routing/setup/)
  + [Configure rules and addresses](/email-routing/setup/email-routing-addresses/)
  + [DNS records](/email-routing/setup/email-routing-dns-records/)
  + [Disable Email Routing](/email-routing/setup/disable-email-routing/)
  + [Configure MTA-STS](/email-routing/setup/mta-sts/)
  + [Subdomains](/email-routing/setup/subdomains/)
* Email Workers

   
  + [Overview](/email-routing/email-workers/)
  + [Enable Email Workers](/email-routing/email-workers/enable-email-workers/)
  + [Edit Email Workers](/email-routing/email-workers/edit-email-workers/)
  + [Reply to emails from Workers](/email-routing/email-workers/reply-email-workers/)
  + [Send emails from Workers](/email-routing/email-workers/send-email-workers/)
  + [Runtime API](/email-routing/email-workers/runtime-api/)
  + [Local Development Beta](/email-routing/email-workers/local-development/)
  + [Demos](/email-routing/email-workers/demos/)
* Troubleshooting

   
  + [Overview](/email-routing/troubleshooting/)
  + [DNS records](/email-routing/troubleshooting/email-routing-dns-records/)
  + [SPF records](/email-routing/troubleshooting/email-routing-spf-records/)
* [Limits](/email-routing/limits/)
* [Postmaster](/email-routing/postmaster/)
* [API reference â API](/api/resources/email_routing/subresources/addresses/methods/list/)
* LLM resources

   
  + [llms.txt](/llms.txt)
  + [prompt.txt](/workers/prompt.txt)
  + [Email Routing llms-full.txt](/email-routing/llms-full.txt)
  + [Developer Platform llms-full.txt](/developer-platform/llms-full.txt)

 

[GitHub](https://github.com/cloudflare/cloudflare-docs)[X.com](https://x.com/cloudflare)[YouTube](https://www.youtube.com/cloudflare)

  Select theme   DarkLightAuto

On this page

* [Overview](#_top)
* [Background](#background)
* [Syntax: ES modules](#syntax-es-modules) 
  + [Parameters](#parameters)
* [Syntax: Service Worker](#syntax-service-worker) 
  + [Properties](#properties)
* [ForwardableEmailMessage definition](#forwardableemailmessage-definition)
* [EmailMessage definition](#emailmessage-definition)

On this page
------------

* [Overview](#_top)
* [Background](#background)
* [Syntax: ES modules](#syntax-es-modules) 
  + [Parameters](#parameters)
* [Syntax: Service Worker](#syntax-service-worker) 
  + [Properties](#properties)
* [ForwardableEmailMessage definition](#forwardableemailmessage-definition)
* [EmailMessage definition](#emailmessage-definition)
   
 

Was this helpful?
-----------------

   

[Edit](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/email-workers/runtime-api.mdx)  [Issue](https://github.com/cloudflare/cloudflare-docs/issues/new/choose)

1. [Products](/products/)
2. â¦
3. [Email Routing](/email-routing/)
4. [Email Workers](/email-routing/email-workers/)
5. [Runtime API](/email-routing/email-workers/runtime-api/)
    Page options

Runtime API
===========

Background
----------

An `EmailEvent` is the event type to programmatically process your emails with a Worker. You can reject, forward, or drop emails according to the logic you construct in your Worker.

---

Syntax: ES modules
------------------

`EmailEvent` can be handled in Workers functions written using the [ES modules format](/workers/reference/migrate-to-module-workers/) by adding an `email` function to your module's exported handlers:

```


export default {



async email(message, env, ctx) {



await message.forward("<YOUR_EMAIL>");



},



};


```

### Parameters

* `message` ForwardableEmailMessage

  + A [`ForwardableEmailMessage` object](#forwardableemailmessage-definition).
* `env` object

  + An object containing the bindings associated with your Worker using ES modules format, such as KV namespaces and Durable Objects.
* `ctx` object

  + An object containing the context associated with your Worker using ES modules format. Currently, this object just contains the `waitUntil` function.

---

Syntax: Service Worker
----------------------

Service Workers are deprecated

Service Workers are deprecated but still supported. We recommend using [Module Workers](/workers/reference/migrate-to-module-workers/) instead. New features may not be supported for Service Workers.

`EmailEvent` can be handled in Workers functions written using the Service Worker syntax by attaching to the `email` event with `addEventListener`:

```


addEventListener("email", async (event) => {



await event.message.forward("<YOUR_EMAIL>");



});


```

### Properties

* `event.message` ForwardableEmailMessage

  + An [`ForwardableEmailMessage` object](#forwardableemailmessage-definition).

---

`ForwardableEmailMessage` definition
------------------------------------

```


interface ForwardableEmailMessage<Body = unknown> {



readonly from: string;



readonly to: string;



readonly headers: Headers;



readonly raw: ReadableStream;



readonly rawSize: number;



public constructor(from: string, to: string, raw: ReadableStream | string);



setReject(reason: string): void;



forward(rcptTo: string, headers?: Headers): Promise<void>;



reply(message: EmailMessage): Promise<void>;



}


```

An email message that is sent to a consumer Worker and can be rejected/forwarded.

* `from` string

  + `Envelope From` attribute of the email message.
* `to` string

  + `Envelope To` attribute of the email message.
* `headers` Headers

  + A [`Headers` object â](https://developer.mozilla.org/en-US/docs/Web/API/Headers).
* `raw` ReadableStream

  + [Stream](/workers/runtime-apis/streams/readablestream) of the email message content.
* `rawSize` number

  + Size of the email message content.
* `setReject(reasonstring)` : void

  + Reject this email message by returning a permanent SMTP error back to the connecting client, including the given reason.
* `forward(rcptTostring, headersHeadersoptional)` : Promise

  + Forward this email message to a verified destination address of the account. If you want, you can add extra headers to the email message. Only `X-*` headers are allowed.
  + When the promise resolves, the message is confirmed to be forwarded to a verified destination address.
* `reply(EmailMessage)` : Promise

  + Reply to the sender of this email message with a new EmailMessage object.
  + When the promise resolves, the message is confirmed to be replied.

`EmailMessage` definition
-------------------------

```


interface EmailMessage {



readonly from: string;



readonly to: string;



}


```

An email message that can be sent from a Worker.

* `from` string

  + `Envelope From` attribute of the email message.
* `to` string

  + `Envelope To` attribute of the email message.

Was this helpful?
-----------------

[Edit page](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/email-workers/runtime-api.mdx)

Last updated: May 7, 2025

[Previous   
 Send emails from Workers](/email-routing/email-workers/send-email-workers/)   [Next   
 Local Development](/email-routing/email-workers/local-development/)

* **Resources**
* [API](/api/)
* [New to Cloudflare?](/fundamentals/)
* [Products](/products/)
* [Sponsorships](/sponsorships/)
* [Open Source](https://github.com/cloudflare)

* **Support**
* [Help Center](https://support.cloudflare.com/)
* [System Status](https://www.cloudflarestatus.com/)
* [Compliance](https://www.cloudflare.com/trust-hub/compliance-resources/)
* [GDPR](https://www.cloudflare.com/trust-hub/gdpr/)

* **Company**
* [cloudflare.com](https://www.cloudflare.com/)
* [Our team](https://www.cloudflare.com/people/)
* [Careers](https://www.cloudflare.com/careers/)

* **Tools**
* [Cloudflare Radar](https://radar.cloudflare.com/)
* [Speed Test](https://speed.cloudflare.com/)
* [Is BGP Safe Yet?](https://isbgpsafeyet.com/)
* [RPKI Toolkit](https://rpki.cloudflare.com/)
* [Certificate Transparency](https://ct.cloudflare.com/)

* **Community**
* [X](https://x.com/cloudflare)
* [Discord](http://discord.cloudflare.com/)
* [YouTube](https://www.youtube.com/cloudflare)
* [GitHub](https://github.com/cloudflare/cloudflare-docs)

* 2025 Cloudflare, Inc.
* [Privacy Policy](https://www.cloudflare.com/privacypolicy/)
* [Terms of Use](https://www.cloudflare.com/website-terms/)
* [Report Security Issues](https://www.cloudflare.com/disclosure/)
* [Trademark](https://www.cloudflare.com/trademark/)
* ![privacy options](/_astro/privacyoptions.BU_YGpVA_22PXh4.svg) Cookie Settings

 

---

## https://developers.cloudflare.com/email-routing/email-workers/local-development/

    Local Development Â· Cloudflare Email Routing docs






  [Skip to content](#_top)

[![](/_astro/logo.p_ySeMR1.svg)  Cloudflare Docs](/) 

Search

[Docs Directory](/products/)[APIs](https://developers.cloudflare.com/api/)[SDKs](/fundamentals/api/reference/sdks/)Help

 [Log in](https://dash.cloudflare.com/)   Select theme   DarkLightAuto

        

[**Email Routing**](/email-routing/)   

* [Overview](/email-routing/)
* Get started

   
  + [Overview](/email-routing/get-started/)
  + [Enable Email Routing](/email-routing/get-started/enable-email-routing/)
  + [Test Email Routing](/email-routing/get-started/test-email-routing/)
  + [Analytics](/email-routing/get-started/email-routing-analytics/)
  + [Audit logs](/email-routing/get-started/audit-logs/)
* Setup

   
  + [Overview](/email-routing/setup/)
  + [Configure rules and addresses](/email-routing/setup/email-routing-addresses/)
  + [DNS records](/email-routing/setup/email-routing-dns-records/)
  + [Disable Email Routing](/email-routing/setup/disable-email-routing/)
  + [Configure MTA-STS](/email-routing/setup/mta-sts/)
  + [Subdomains](/email-routing/setup/subdomains/)
* Email Workers

   
  + [Overview](/email-routing/email-workers/)
  + [Enable Email Workers](/email-routing/email-workers/enable-email-workers/)
  + [Edit Email Workers](/email-routing/email-workers/edit-email-workers/)
  + [Reply to emails from Workers](/email-routing/email-workers/reply-email-workers/)
  + [Send emails from Workers](/email-routing/email-workers/send-email-workers/)
  + [Runtime API](/email-routing/email-workers/runtime-api/)
  + [Local Development Beta](/email-routing/email-workers/local-development/)
  + [Demos](/email-routing/email-workers/demos/)
* Troubleshooting

   
  + [Overview](/email-routing/troubleshooting/)
  + [DNS records](/email-routing/troubleshooting/email-routing-dns-records/)
  + [SPF records](/email-routing/troubleshooting/email-routing-spf-records/)
* [Limits](/email-routing/limits/)
* [Postmaster](/email-routing/postmaster/)
* [API reference â API](/api/resources/email_routing/subresources/addresses/methods/list/)
* LLM resources

   
  + [llms.txt](/llms.txt)
  + [prompt.txt](/workers/prompt.txt)
  + [Email Routing llms-full.txt](/email-routing/llms-full.txt)
  + [Developer Platform llms-full.txt](/developer-platform/llms-full.txt)

 

[GitHub](https://github.com/cloudflare/cloudflare-docs)[X.com](https://x.com/cloudflare)[YouTube](https://www.youtube.com/cloudflare)

  Select theme   DarkLightAuto

On this page

* [Overview](#_top)
* [Receive an email](#receive-an-email)
* [Send an email](#send-an-email)
* [Reply to and forward messages](#reply-to-and-forward-messages)

On this page
------------

* [Overview](#_top)
* [Receive an email](#receive-an-email)
* [Send an email](#send-an-email)
* [Reply to and forward messages](#reply-to-and-forward-messages)
   
 

Was this helpful?
-----------------

   

[Edit](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/email-workers/local-development.mdx)  [Issue](https://github.com/cloudflare/cloudflare-docs/issues/new/choose)

1. [Products](/products/)
2. â¦
3. [Email Routing](/email-routing/)
4. [Email Workers](/email-routing/email-workers/)
5. [Local Development](/email-routing/email-workers/local-development/)
    Page options

Local Development
=================

You can test the behavior of an Email Worker script in local development using [wrangler dev](/workers/wrangler/commands/#dev).

This is the minimal wrangler configuration required to run an Email Worker locally:

* [wrangler.jsonc](#tab-panel-1131)
* [wrangler.toml](#tab-panel-1132)

```


{



"send_email": [



{



"name": "EMAIL"



}



]



}


```

```


[[send_email]]



name = "EMAIL"


```

  


Note

If you want to deploy your script you need to [enable Email Routing](/email-routing/get-started/enable-email-routing/) and have at least one verified [destination address](/email-routing/setup/email-routing-addresses/#destination-addresses).

You can now test receiving, replying, and sending emails in your local environment.

Receive an email
----------------

Consider this example Email Worker script that uses the open source [`postal-mime` â](https://www.npmjs.com/package/postal-mime) email parser:

```


import * as PostalMime from 'postal-mime';



export default {



async email(message, env, ctx) {



const parser = new PostalMime.default();



const rawEmail = new Response(message.raw);



const email = await parser.parse(await rawEmail.arrayBuffer());



console.log(email);



},



};


```

Now when you run `npx wrangler dev`, wrangler will expose a local `/cdn-cgi/handler/email` endpoint that you can `POST` email messages to and trigger your Worker's `email()` handler:

Terminal window

```


curl --request POST 'http://localhost:8787/cdn-cgi/handler/email' \



--url-query 'from=sender@example.com' \



--url-query 'to=recipient@example.com' \



--header 'Content-Type: application/json' \



--data-raw 'Received: from smtp.example.com (127.0.0.1)



by cloudflare-email.com (unknown) id 4fwwffRXOpyR



for <recipient@example.com>; Tue, 27 Aug 2024 15:50:20 +0000



From: "John" <sender@example.com>



Reply-To: sender@example.com



To: recipient@example.com



Subject: Testing Email Workers Local Dev



Content-Type: text/html; charset="windows-1252"



X-Mailer: Curl



Date: Tue, 27 Aug 2024 08:49:44 -0700



Message-ID: <6114391943504294873000@ZSH-GHOSTTY>



Hi there'


```

This is what you get in the console:

```


{



headers: [



{



key: 'received',



value: 'from smtp.example.com (127.0.0.1) by cloudflare-email.com (unknown) id 4fwwffRXOpyR for <recipient@example.com>; Tue, 27 Aug 2024 15:50:20 +0000'



},



{ key: 'from', value: '"John" <sender@example.com>' },



{ key: 'reply-to', value: 'sender@example.com' },



{ key: 'to', value: 'recipient@example.com' },



{ key: 'subject', value: 'Testing Email Workers Local Dev' },



{ key: 'content-type', value: 'text/html; charset="windows-1252"' },



{ key: 'x-mailer', value: 'Curl' },



{ key: 'date', value: 'Tue, 27 Aug 2024 08:49:44 -0700' },



{



key: 'message-id',



value: '<6114391943504294873000@ZSH-GHOSTTY>'



}



],



from: { address: 'sender@example.com', name: 'John' },



to: [ { address: 'recipient@example.com', name: '' } ],



replyTo: [ { address: 'sender@example.com', name: '' } ],



subject: 'Testing Email Workers Local Dev',



messageId: '<6114391943504294873000@ZSH-GHOSTTY>',



date: '2024-08-27T15:49:44.000Z',



html: 'Hi there\n',



attachments: []



}


```

Send an email
-------------

Wrangler can also simulate sending emails locally. Consider this example Email Worker script that uses the [`mimetext` â](https://www.npmjs.com/package/mimetext) npm package:

```


import { EmailMessage } from "cloudflare:email";



import { createMimeMessage } from 'mimetext';



export default {



async fetch(request, env, ctx) {



const msg = createMimeMessage();



msg.setSender({ name: 'Sending email test', addr: 'sender@example.com' });



msg.setRecipient('recipient@example.com');



msg.setSubject('An email generated in a worker');



msg.addMessage({



contentType: 'text/plain',



data: `Congratulations, you just sent an email from a worker.`,



});



var message = new EmailMessage('sender@example.com', 'recipient@example.com', msg.asRaw());



await env.EMAIL.send(message);



return Response.json({ ok: true });



}



};


```

Now when you run `npx wrangler dev`, go to [http://localhost:8787/ â](http://localhost:8787/) to trigger the `fetch()` handler and send the email. You will see the follow message in your terminal:

```


â Starting local server...



[wrangler:inf] Ready on http://localhost:8787



[wrangler:inf] GET / 200 OK (19ms)



[wrangler:inf] send_email binding called with the following message:



/var/folders/33/pn86qymd0w50htvsjp93rys40000gn/T/miniflare-f9be031ff417b2e67f2ac4cf94cb1b40/files/email/33e0a255-a7df-4f40-b712-0291806ed2b3.eml


```

Wrangler simulated `env.EMAIL.send()` by writing the email to a local file in [eml â](https://datatracker.ietf.org/doc/html/rfc5322) format. The file contains the raw email message:

```


Date: Fri, 04 Apr 2025 12:27:08 +0000



From: =?utf-8?B?U2VuZGluZyBlbWFpbCB0ZXN0?= <sender@example.com>



To: <recipient@example.com>



Message-ID: <2s95plkazox@example.com>



Subject: =?utf-8?B?QW4gZW1haWwgZ2VuZXJhdGVkIGluIGEgd29ya2Vy?=



MIME-Version: 1.0



Content-Type: text/plain; charset=UTF-8



Content-Transfer-Encoding: 7bit



Congratulations, you just sent an email from a worker.


```

Reply to and forward messages
-----------------------------

Likewise, [`EmailMessage`](/email-routing/email-workers/runtime-api/#emailmessage-definition)'s `forward()` and `reply()` methods are also simulated locally. Consider this Worker that receives an email, parses it, replies to the sender, and forwards the original message to one your verified recipient addresses:

```


import * as PostalMime from 'postal-mime';



import { createMimeMessage } from 'mimetext';



import { EmailMessage } from 'cloudflare:email';



export default {



async email(message, env: any, ctx: any) {



// parses incoming message



const parser = new PostalMime.default();



const rawEmail = new Response(message.raw);



const email = await parser.parse(await rawEmail.arrayBuffer());



// creates some ticket



// const ticket = await createTicket(email);



// creates reply message



const msg = createMimeMessage();



msg.setSender({ name: 'Thank you for your contact', addr: 'sender@example.com' });



msg.setRecipient(message.from);



msg.setHeader('In-Reply-To', message.headers.get('Message-ID'));



msg.setSubject('An email generated in a worker');



msg.addMessage({



contentType: 'text/plain',



data: `This is an automated reply. We received you email with the subject "${email.subject}", and will handle it as soon as possible.`,



});



const replyMessage = new EmailMessage('sender@example.com', message.from, msg.asRaw());



await message.reply(replyMessage);



await message.forward("recipient@example.com");



},



};


```

Run `npx wrangler dev` and use curl to `POST` the same message from the [Receive an email](#receive-an-email) example. Your terminal will show you where to find the replied message in your local disk and to whom the email was forwarded:

```


â Starting local server...



[wrangler:inf] Ready on http://localhost:8787



[wrangler:inf] Email handler replied to sender with the following message:



/var/folders/33/pn86qymd0w50htvsjp93rys40000gn/T/miniflare-381a79d7efa4e991607b30a079f6b17d/files/email/a1db7ebb-ccb4-45ef-b315-df49c6d820c0.eml



[wrangler:inf] Email handler forwarded message with



rcptTo: recipient@example.com


```

Was this helpful?
-----------------

[Edit page](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/email-workers/local-development.mdx)

Last updated: Apr 8, 2025

[Previous   
 Runtime API](/email-routing/email-workers/runtime-api/)   [Next   
 Demos](/email-routing/email-workers/demos/)

* **Resources**
* [API](/api/)
* [New to Cloudflare?](/fundamentals/)
* [Products](/products/)
* [Sponsorships](/sponsorships/)
* [Open Source](https://github.com/cloudflare)

* **Support**
* [Help Center](https://support.cloudflare.com/)
* [System Status](https://www.cloudflarestatus.com/)
* [Compliance](https://www.cloudflare.com/trust-hub/compliance-resources/)
* [GDPR](https://www.cloudflare.com/trust-hub/gdpr/)

* **Company**
* [cloudflare.com](https://www.cloudflare.com/)
* [Our team](https://www.cloudflare.com/people/)
* [Careers](https://www.cloudflare.com/careers/)

* **Tools**
* [Cloudflare Radar](https://radar.cloudflare.com/)
* [Speed Test](https://speed.cloudflare.com/)
* [Is BGP Safe Yet?](https://isbgpsafeyet.com/)
* [RPKI Toolkit](https://rpki.cloudflare.com/)
* [Certificate Transparency](https://ct.cloudflare.com/)

* **Community**
* [X](https://x.com/cloudflare)
* [Discord](http://discord.cloudflare.com/)
* [YouTube](https://www.youtube.com/cloudflare)
* [GitHub](https://github.com/cloudflare/cloudflare-docs)

* 2025 Cloudflare, Inc.
* [Privacy Policy](https://www.cloudflare.com/privacypolicy/)
* [Terms of Use](https://www.cloudflare.com/website-terms/)
* [Report Security Issues](https://www.cloudflare.com/disclosure/)
* [Trademark](https://www.cloudflare.com/trademark/)
* ![privacy options](/_astro/privacyoptions.BU_YGpVA_22PXh4.svg) Cookie Settings

 

---

## https://developers.cloudflare.com/email-routing/email-workers/demos/

    Demos Â· Cloudflare Email Routing docs






  [Skip to content](#_top)

[![](/_astro/logo.p_ySeMR1.svg)  Cloudflare Docs](/) 

Search

[Docs Directory](/products/)[APIs](https://developers.cloudflare.com/api/)[SDKs](/fundamentals/api/reference/sdks/)Help

 [Log in](https://dash.cloudflare.com/)   Select theme   DarkLightAuto

        

[**Email Routing**](/email-routing/)   

* [Overview](/email-routing/)
* Get started

   
  + [Overview](/email-routing/get-started/)
  + [Enable Email Routing](/email-routing/get-started/enable-email-routing/)
  + [Test Email Routing](/email-routing/get-started/test-email-routing/)
  + [Analytics](/email-routing/get-started/email-routing-analytics/)
  + [Audit logs](/email-routing/get-started/audit-logs/)
* Setup

   
  + [Overview](/email-routing/setup/)
  + [Configure rules and addresses](/email-routing/setup/email-routing-addresses/)
  + [DNS records](/email-routing/setup/email-routing-dns-records/)
  + [Disable Email Routing](/email-routing/setup/disable-email-routing/)
  + [Configure MTA-STS](/email-routing/setup/mta-sts/)
  + [Subdomains](/email-routing/setup/subdomains/)
* Email Workers

   
  + [Overview](/email-routing/email-workers/)
  + [Enable Email Workers](/email-routing/email-workers/enable-email-workers/)
  + [Edit Email Workers](/email-routing/email-workers/edit-email-workers/)
  + [Reply to emails from Workers](/email-routing/email-workers/reply-email-workers/)
  + [Send emails from Workers](/email-routing/email-workers/send-email-workers/)
  + [Runtime API](/email-routing/email-workers/runtime-api/)
  + [Local Development Beta](/email-routing/email-workers/local-development/)
  + [Demos](/email-routing/email-workers/demos/)
* Troubleshooting

   
  + [Overview](/email-routing/troubleshooting/)
  + [DNS records](/email-routing/troubleshooting/email-routing-dns-records/)
  + [SPF records](/email-routing/troubleshooting/email-routing-spf-records/)
* [Limits](/email-routing/limits/)
* [Postmaster](/email-routing/postmaster/)
* [API reference â API](/api/resources/email_routing/subresources/addresses/methods/list/)
* LLM resources

   
  + [llms.txt](/llms.txt)
  + [prompt.txt](/workers/prompt.txt)
  + [Email Routing llms-full.txt](/email-routing/llms-full.txt)
  + [Developer Platform llms-full.txt](/developer-platform/llms-full.txt)

 

[GitHub](https://github.com/cloudflare/cloudflare-docs)[X.com](https://x.com/cloudflare)[YouTube](https://www.youtube.com/cloudflare)

  Select theme   DarkLightAuto

On this page

* [Overview](#_top)
* [Demos](#demos)

On this page
------------

* [Overview](#_top)
* [Demos](#demos)
   
 

Was this helpful?
-----------------

   

[Edit](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/email-workers/demos.mdx)  [Issue](https://github.com/cloudflare/cloudflare-docs/issues/new/choose)

1. [Products](/products/)
2. â¦
3. [Email Routing](/email-routing/)
4. [Email Workers](/email-routing/email-workers/)
5. [Demos](/email-routing/email-workers/demos/)
    Page options

Demos
=====

Learn how you can use Email Workers within your existing architecture.

Demos
-----

Explore the following demo applications for Email Workers.

* [DMARC Email Worker: â](https://github.com/cloudflare/dmarc-email-worker) A Cloudflare worker script to process incoming DMARC reports, store them, and produce analytics.

Was this helpful?
-----------------

[Edit page](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/email-workers/demos.mdx)

Last updated: Apr 8, 2025

[Previous   
 Local Development](/email-routing/email-workers/local-development/)   [Next   
 Troubleshooting](/email-routing/troubleshooting/)

* **Resources**
* [API](/api/)
* [New to Cloudflare?](/fundamentals/)
* [Products](/products/)
* [Sponsorships](/sponsorships/)
* [Open Source](https://github.com/cloudflare)

* **Support**
* [Help Center](https://support.cloudflare.com/)
* [System Status](https://www.cloudflarestatus.com/)
* [Compliance](https://www.cloudflare.com/trust-hub/compliance-resources/)
* [GDPR](https://www.cloudflare.com/trust-hub/gdpr/)

* **Company**
* [cloudflare.com](https://www.cloudflare.com/)
* [Our team](https://www.cloudflare.com/people/)
* [Careers](https://www.cloudflare.com/careers/)

* **Tools**
* [Cloudflare Radar](https://radar.cloudflare.com/)
* [Speed Test](https://speed.cloudflare.com/)
* [Is BGP Safe Yet?](https://isbgpsafeyet.com/)
* [RPKI Toolkit](https://rpki.cloudflare.com/)
* [Certificate Transparency](https://ct.cloudflare.com/)

* **Community**
* [X](https://x.com/cloudflare)
* [Discord](http://discord.cloudflare.com/)
* [YouTube](https://www.youtube.com/cloudflare)
* [GitHub](https://github.com/cloudflare/cloudflare-docs)

* 2025 Cloudflare, Inc.
* [Privacy Policy](https://www.cloudflare.com/privacypolicy/)
* [Terms of Use](https://www.cloudflare.com/website-terms/)
* [Report Security Issues](https://www.cloudflare.com/disclosure/)
* [Trademark](https://www.cloudflare.com/trademark/)
* ![privacy options](/_astro/privacyoptions.BU_YGpVA_22PXh4.svg) Cookie Settings

 

---

## https://developers.cloudflare.com/email-routing/troubleshooting/

    Troubleshooting Â· Cloudflare Email Routing docs






  [Skip to content](#_top)

[![](/_astro/logo.p_ySeMR1.svg)  Cloudflare Docs](/) 

Search

[Docs Directory](/products/)[APIs](https://developers.cloudflare.com/api/)[SDKs](/fundamentals/api/reference/sdks/)Help

 [Log in](https://dash.cloudflare.com/)   Select theme   DarkLightAuto

        

[**Email Routing**](/email-routing/)   

* [Overview](/email-routing/)
* Get started

   
  + [Overview](/email-routing/get-started/)
  + [Enable Email Routing](/email-routing/get-started/enable-email-routing/)
  + [Test Email Routing](/email-routing/get-started/test-email-routing/)
  + [Analytics](/email-routing/get-started/email-routing-analytics/)
  + [Audit logs](/email-routing/get-started/audit-logs/)
* Setup

   
  + [Overview](/email-routing/setup/)
  + [Configure rules and addresses](/email-routing/setup/email-routing-addresses/)
  + [DNS records](/email-routing/setup/email-routing-dns-records/)
  + [Disable Email Routing](/email-routing/setup/disable-email-routing/)
  + [Configure MTA-STS](/email-routing/setup/mta-sts/)
  + [Subdomains](/email-routing/setup/subdomains/)
* Email Workers

   
  + [Overview](/email-routing/email-workers/)
  + [Enable Email Workers](/email-routing/email-workers/enable-email-workers/)
  + [Edit Email Workers](/email-routing/email-workers/edit-email-workers/)
  + [Reply to emails from Workers](/email-routing/email-workers/reply-email-workers/)
  + [Send emails from Workers](/email-routing/email-workers/send-email-workers/)
  + [Runtime API](/email-routing/email-workers/runtime-api/)
  + [Local Development Beta](/email-routing/email-workers/local-development/)
  + [Demos](/email-routing/email-workers/demos/)
* Troubleshooting

   
  + [Overview](/email-routing/troubleshooting/)
  + [DNS records](/email-routing/troubleshooting/email-routing-dns-records/)
  + [SPF records](/email-routing/troubleshooting/email-routing-spf-records/)
* [Limits](/email-routing/limits/)
* [Postmaster](/email-routing/postmaster/)
* [API reference â API](/api/resources/email_routing/subresources/addresses/methods/list/)
* LLM resources

   
  + [llms.txt](/llms.txt)
  + [prompt.txt](/workers/prompt.txt)
  + [Email Routing llms-full.txt](/email-routing/llms-full.txt)
  + [Developer Platform llms-full.txt](/developer-platform/llms-full.txt)

 

[GitHub](https://github.com/cloudflare/cloudflare-docs)[X.com](https://x.com/cloudflare)[YouTube](https://www.youtube.com/cloudflare)

  Select theme   DarkLightAuto

On this page

* [Overview](#_top)

On this page
------------

* [Overview](#_top)
   
 

Was this helpful?
-----------------

   

[Edit](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/troubleshooting/index.mdx)  [Issue](https://github.com/cloudflare/cloudflare-docs/issues/new/choose)

1. [Products](/products/)
2. â¦
3. [Email Routing](/email-routing/)
4. [Troubleshooting](/email-routing/troubleshooting/)
    Page options

Troubleshooting
===============

Email Routing warns you when your DNS records are not properly configured. In Email Routing's **Overview** page, you will see a message explaining what type of problem your account's DNS records have.

Refer to Email Routing's **Settings** tab on the dashboard for more information. Email Routing will list missing DNS records or warn you about duplicate sender policy framework (SPF) records, for example.

* [DNS records](/email-routing/troubleshooting/email-routing-dns-records/)
* [SPF records](/email-routing/troubleshooting/email-routing-spf-records/)

Was this helpful?
-----------------

[Edit page](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/troubleshooting/index.mdx)

Last updated: Aug 13, 2024

[Previous   
 Demos](/email-routing/email-workers/demos/)   [Next   
 DNS records](/email-routing/troubleshooting/email-routing-dns-records/)

* **Resources**
* [API](/api/)
* [New to Cloudflare?](/fundamentals/)
* [Products](/products/)
* [Sponsorships](/sponsorships/)
* [Open Source](https://github.com/cloudflare)

* **Support**
* [Help Center](https://support.cloudflare.com/)
* [System Status](https://www.cloudflarestatus.com/)
* [Compliance](https://www.cloudflare.com/trust-hub/compliance-resources/)
* [GDPR](https://www.cloudflare.com/trust-hub/gdpr/)

* **Company**
* [cloudflare.com](https://www.cloudflare.com/)
* [Our team](https://www.cloudflare.com/people/)
* [Careers](https://www.cloudflare.com/careers/)

* **Tools**
* [Cloudflare Radar](https://radar.cloudflare.com/)
* [Speed Test](https://speed.cloudflare.com/)
* [Is BGP Safe Yet?](https://isbgpsafeyet.com/)
* [RPKI Toolkit](https://rpki.cloudflare.com/)
* [Certificate Transparency](https://ct.cloudflare.com/)

* **Community**
* [X](https://x.com/cloudflare)
* [Discord](http://discord.cloudflare.com/)
* [YouTube](https://www.youtube.com/cloudflare)
* [GitHub](https://github.com/cloudflare/cloudflare-docs)

* 2025 Cloudflare, Inc.
* [Privacy Policy](https://www.cloudflare.com/privacypolicy/)
* [Terms of Use](https://www.cloudflare.com/website-terms/)
* [Report Security Issues](https://www.cloudflare.com/disclosure/)
* [Trademark](https://www.cloudflare.com/trademark/)
* ![privacy options](/_astro/privacyoptions.BU_YGpVA_22PXh4.svg) Cookie Settings

 

---

## https://developers.cloudflare.com/email-routing/troubleshooting/email-routing-dns-records/

    Troubleshooting misconfigured DNS records Â· Cloudflare Email Routing docs






  [Skip to content](#_top)

[![](/_astro/logo.p_ySeMR1.svg)  Cloudflare Docs](/) 

Search

[Docs Directory](/products/)[APIs](https://developers.cloudflare.com/api/)[SDKs](/fundamentals/api/reference/sdks/)Help

 [Log in](https://dash.cloudflare.com/)   Select theme   DarkLightAuto

        

[**Email Routing**](/email-routing/)   

* [Overview](/email-routing/)
* Get started

   
  + [Overview](/email-routing/get-started/)
  + [Enable Email Routing](/email-routing/get-started/enable-email-routing/)
  + [Test Email Routing](/email-routing/get-started/test-email-routing/)
  + [Analytics](/email-routing/get-started/email-routing-analytics/)
  + [Audit logs](/email-routing/get-started/audit-logs/)
* Setup

   
  + [Overview](/email-routing/setup/)
  + [Configure rules and addresses](/email-routing/setup/email-routing-addresses/)
  + [DNS records](/email-routing/setup/email-routing-dns-records/)
  + [Disable Email Routing](/email-routing/setup/disable-email-routing/)
  + [Configure MTA-STS](/email-routing/setup/mta-sts/)
  + [Subdomains](/email-routing/setup/subdomains/)
* Email Workers

   
  + [Overview](/email-routing/email-workers/)
  + [Enable Email Workers](/email-routing/email-workers/enable-email-workers/)
  + [Edit Email Workers](/email-routing/email-workers/edit-email-workers/)
  + [Reply to emails from Workers](/email-routing/email-workers/reply-email-workers/)
  + [Send emails from Workers](/email-routing/email-workers/send-email-workers/)
  + [Runtime API](/email-routing/email-workers/runtime-api/)
  + [Local Development Beta](/email-routing/email-workers/local-development/)
  + [Demos](/email-routing/email-workers/demos/)
* Troubleshooting

   
  + [Overview](/email-routing/troubleshooting/)
  + [DNS records](/email-routing/troubleshooting/email-routing-dns-records/)
  + [SPF records](/email-routing/troubleshooting/email-routing-spf-records/)
* [Limits](/email-routing/limits/)
* [Postmaster](/email-routing/postmaster/)
* [API reference â API](/api/resources/email_routing/subresources/addresses/methods/list/)
* LLM resources

   
  + [llms.txt](/llms.txt)
  + [prompt.txt](/workers/prompt.txt)
  + [Email Routing llms-full.txt](/email-routing/llms-full.txt)
  + [Developer Platform llms-full.txt](/developer-platform/llms-full.txt)

 

[GitHub](https://github.com/cloudflare/cloudflare-docs)[X.com](https://x.com/cloudflare)[YouTube](https://www.youtube.com/cloudflare)

  Select theme   DarkLightAuto

On this page

* [Overview](#_top)

On this page
------------

* [Overview](#_top)
   
 

Was this helpful?
-----------------

   

[Edit](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/troubleshooting/email-routing-dns-records.mdx)  [Issue](https://github.com/cloudflare/cloudflare-docs/issues/new/choose)

1. [Products](/products/)
2. â¦
3. [Email Routing](/email-routing/)
4. [Troubleshooting](/email-routing/troubleshooting/)
5. [DNS records](/email-routing/troubleshooting/email-routing-dns-records/)
    Page options

DNS records
===========

1. Log in to the [Cloudflare dashboard â](https://dash.cloudflare.com/) and select your account and domain.
2. Go to **Email** > **Email Routing** > **Settings**. Email Routing will show you the status of your DNS records, such as `Missing`.
3. Select **Enable Email Routing**.
4. The next page will show you what kind of action is needed. For example, if you are missing DNS records, select **Add records and enable**.

If there is a problem with your SPF records, refer to [Troubleshooting SPF records](/email-routing/troubleshooting/email-routing-spf-records/).

Was this helpful?
-----------------

[Edit page](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/troubleshooting/email-routing-dns-records.mdx)

Last updated: Aug 13, 2024

[Previous   
 Troubleshooting](/email-routing/troubleshooting/)   [Next   
 SPF records](/email-routing/troubleshooting/email-routing-spf-records/)

* **Resources**
* [API](/api/)
* [New to Cloudflare?](/fundamentals/)
* [Products](/products/)
* [Sponsorships](/sponsorships/)
* [Open Source](https://github.com/cloudflare)

* **Support**
* [Help Center](https://support.cloudflare.com/)
* [System Status](https://www.cloudflarestatus.com/)
* [Compliance](https://www.cloudflare.com/trust-hub/compliance-resources/)
* [GDPR](https://www.cloudflare.com/trust-hub/gdpr/)

* **Company**
* [cloudflare.com](https://www.cloudflare.com/)
* [Our team](https://www.cloudflare.com/people/)
* [Careers](https://www.cloudflare.com/careers/)

* **Tools**
* [Cloudflare Radar](https://radar.cloudflare.com/)
* [Speed Test](https://speed.cloudflare.com/)
* [Is BGP Safe Yet?](https://isbgpsafeyet.com/)
* [RPKI Toolkit](https://rpki.cloudflare.com/)
* [Certificate Transparency](https://ct.cloudflare.com/)

* **Community**
* [X](https://x.com/cloudflare)
* [Discord](http://discord.cloudflare.com/)
* [YouTube](https://www.youtube.com/cloudflare)
* [GitHub](https://github.com/cloudflare/cloudflare-docs)

* 2025 Cloudflare, Inc.
* [Privacy Policy](https://www.cloudflare.com/privacypolicy/)
* [Terms of Use](https://www.cloudflare.com/website-terms/)
* [Report Security Issues](https://www.cloudflare.com/disclosure/)
* [Trademark](https://www.cloudflare.com/trademark/)
* ![privacy options](/_astro/privacyoptions.BU_YGpVA_22PXh4.svg) Cookie Settings

 

---

## https://developers.cloudflare.com/email-routing/troubleshooting/email-routing-spf-records/

    Troubleshooting SPF records Â· Cloudflare Email Routing docs






  [Skip to content](#_top)

[![](/_astro/logo.p_ySeMR1.svg)  Cloudflare Docs](/) 

Search

[Docs Directory](/products/)[APIs](https://developers.cloudflare.com/api/)[SDKs](/fundamentals/api/reference/sdks/)Help

 [Log in](https://dash.cloudflare.com/)   Select theme   DarkLightAuto

        

[**Email Routing**](/email-routing/)   

* [Overview](/email-routing/)
* Get started

   
  + [Overview](/email-routing/get-started/)
  + [Enable Email Routing](/email-routing/get-started/enable-email-routing/)
  + [Test Email Routing](/email-routing/get-started/test-email-routing/)
  + [Analytics](/email-routing/get-started/email-routing-analytics/)
  + [Audit logs](/email-routing/get-started/audit-logs/)
* Setup

   
  + [Overview](/email-routing/setup/)
  + [Configure rules and addresses](/email-routing/setup/email-routing-addresses/)
  + [DNS records](/email-routing/setup/email-routing-dns-records/)
  + [Disable Email Routing](/email-routing/setup/disable-email-routing/)
  + [Configure MTA-STS](/email-routing/setup/mta-sts/)
  + [Subdomains](/email-routing/setup/subdomains/)
* Email Workers

   
  + [Overview](/email-routing/email-workers/)
  + [Enable Email Workers](/email-routing/email-workers/enable-email-workers/)
  + [Edit Email Workers](/email-routing/email-workers/edit-email-workers/)
  + [Reply to emails from Workers](/email-routing/email-workers/reply-email-workers/)
  + [Send emails from Workers](/email-routing/email-workers/send-email-workers/)
  + [Runtime API](/email-routing/email-workers/runtime-api/)
  + [Local Development Beta](/email-routing/email-workers/local-development/)
  + [Demos](/email-routing/email-workers/demos/)
* Troubleshooting

   
  + [Overview](/email-routing/troubleshooting/)
  + [DNS records](/email-routing/troubleshooting/email-routing-dns-records/)
  + [SPF records](/email-routing/troubleshooting/email-routing-spf-records/)
* [Limits](/email-routing/limits/)
* [Postmaster](/email-routing/postmaster/)
* [API reference â API](/api/resources/email_routing/subresources/addresses/methods/list/)
* LLM resources

   
  + [llms.txt](/llms.txt)
  + [prompt.txt](/workers/prompt.txt)
  + [Email Routing llms-full.txt](/email-routing/llms-full.txt)
  + [Developer Platform llms-full.txt](/developer-platform/llms-full.txt)

 

[GitHub](https://github.com/cloudflare/cloudflare-docs)[X.com](https://x.com/cloudflare)[YouTube](https://www.youtube.com/cloudflare)

  Select theme   DarkLightAuto

On this page

* [Overview](#_top)

On this page
------------

* [Overview](#_top)
   
 

Was this helpful?
-----------------

   

[Edit](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/troubleshooting/email-routing-spf-records.mdx)  [Issue](https://github.com/cloudflare/cloudflare-docs/issues/new/choose)

1. [Products](/products/)
2. â¦
3. [Email Routing](/email-routing/)
4. [Troubleshooting](/email-routing/troubleshooting/)
5. [SPF records](/email-routing/troubleshooting/email-routing-spf-records/)
    Page options

SPF records
===========

Having multiple [sender policy framework (SPF) records â](https://www.cloudflare.com/learning/dns/dns-records/dns-spf-record/) on your account is not allowed, and will prevent Email Routing from working properly. If your account has multiple SPF records, follow these steps to solve the issue:

1. Log in to the [Cloudflare dashboard â](https://dash.cloudflare.com/) and select your account and domain.
2. Go to **Email** > **Email Routing**. Email Routing will warn you that you have multiple SPF records.
3. Under **View DNS records**, select **Fix records**.
4. Delete the incorrect SPF record.

You should now have your SPF records correctly configured. If you are unsure of which SPF record to delete:

1. Log in to the [Cloudflare dashboard â](https://dash.cloudflare.com/) and select your account and domain.
2. Go to **Email** > **Email Routing**. Email Routing will warn you that you have multiple SPF records.
3. Under **View DNS records**, select **Fix records**.
4. Delete all SPF records.
5. Select **Add records and enable**.

Was this helpful?
-----------------

[Edit page](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/troubleshooting/email-routing-spf-records.mdx)

Last updated: Aug 13, 2024

[Previous   
 DNS records](/email-routing/troubleshooting/email-routing-dns-records/)   [Next   
 Limits](/email-routing/limits/)

* **Resources**
* [API](/api/)
* [New to Cloudflare?](/fundamentals/)
* [Products](/products/)
* [Sponsorships](/sponsorships/)
* [Open Source](https://github.com/cloudflare)

* **Support**
* [Help Center](https://support.cloudflare.com/)
* [System Status](https://www.cloudflarestatus.com/)
* [Compliance](https://www.cloudflare.com/trust-hub/compliance-resources/)
* [GDPR](https://www.cloudflare.com/trust-hub/gdpr/)

* **Company**
* [cloudflare.com](https://www.cloudflare.com/)
* [Our team](https://www.cloudflare.com/people/)
* [Careers](https://www.cloudflare.com/careers/)

* **Tools**
* [Cloudflare Radar](https://radar.cloudflare.com/)
* [Speed Test](https://speed.cloudflare.com/)
* [Is BGP Safe Yet?](https://isbgpsafeyet.com/)
* [RPKI Toolkit](https://rpki.cloudflare.com/)
* [Certificate Transparency](https://ct.cloudflare.com/)

* **Community**
* [X](https://x.com/cloudflare)
* [Discord](http://discord.cloudflare.com/)
* [YouTube](https://www.youtube.com/cloudflare)
* [GitHub](https://github.com/cloudflare/cloudflare-docs)

* 2025 Cloudflare, Inc.
* [Privacy Policy](https://www.cloudflare.com/privacypolicy/)
* [Terms of Use](https://www.cloudflare.com/website-terms/)
* [Report Security Issues](https://www.cloudflare.com/disclosure/)
* [Trademark](https://www.cloudflare.com/trademark/)
* ![privacy options](/_astro/privacyoptions.BU_YGpVA_22PXh4.svg) Cookie Settings

 

---

## https://developers.cloudflare.com/email-routing/limits/

    Limits Â· Cloudflare Email Routing docs






  [Skip to content](#_top)

[![](/_astro/logo.p_ySeMR1.svg)  Cloudflare Docs](/) 

Search

[Docs Directory](/products/)[APIs](https://developers.cloudflare.com/api/)[SDKs](/fundamentals/api/reference/sdks/)Help

 [Log in](https://dash.cloudflare.com/)   Select theme   DarkLightAuto

        

[**Email Routing**](/email-routing/)   

* [Overview](/email-routing/)
* Get started

   
  + [Overview](/email-routing/get-started/)
  + [Enable Email Routing](/email-routing/get-started/enable-email-routing/)
  + [Test Email Routing](/email-routing/get-started/test-email-routing/)
  + [Analytics](/email-routing/get-started/email-routing-analytics/)
  + [Audit logs](/email-routing/get-started/audit-logs/)
* Setup

   
  + [Overview](/email-routing/setup/)
  + [Configure rules and addresses](/email-routing/setup/email-routing-addresses/)
  + [DNS records](/email-routing/setup/email-routing-dns-records/)
  + [Disable Email Routing](/email-routing/setup/disable-email-routing/)
  + [Configure MTA-STS](/email-routing/setup/mta-sts/)
  + [Subdomains](/email-routing/setup/subdomains/)
* Email Workers

   
  + [Overview](/email-routing/email-workers/)
  + [Enable Email Workers](/email-routing/email-workers/enable-email-workers/)
  + [Edit Email Workers](/email-routing/email-workers/edit-email-workers/)
  + [Reply to emails from Workers](/email-routing/email-workers/reply-email-workers/)
  + [Send emails from Workers](/email-routing/email-workers/send-email-workers/)
  + [Runtime API](/email-routing/email-workers/runtime-api/)
  + [Local Development Beta](/email-routing/email-workers/local-development/)
  + [Demos](/email-routing/email-workers/demos/)
* Troubleshooting

   
  + [Overview](/email-routing/troubleshooting/)
  + [DNS records](/email-routing/troubleshooting/email-routing-dns-records/)
  + [SPF records](/email-routing/troubleshooting/email-routing-spf-records/)
* [Limits](/email-routing/limits/)
* [Postmaster](/email-routing/postmaster/)
* [API reference â API](/api/resources/email_routing/subresources/addresses/methods/list/)
* LLM resources

   
  + [llms.txt](/llms.txt)
  + [prompt.txt](/workers/prompt.txt)
  + [Email Routing llms-full.txt](/email-routing/llms-full.txt)
  + [Developer Platform llms-full.txt](/developer-platform/llms-full.txt)

 

[GitHub](https://github.com/cloudflare/cloudflare-docs)[X.com](https://x.com/cloudflare)[YouTube](https://www.youtube.com/cloudflare)

  Select theme   DarkLightAuto

On this page

* [Overview](#_top)
* [Email Workers size limits](#email-workers-size-limits)
* [Message size](#message-size)
* [Rules and addresses](#rules-and-addresses)
* [Email Routing summary for emails sent through Workers](#email-routing-summary-for-emails-sent-through-workers)

On this page
------------

* [Overview](#_top)
* [Email Workers size limits](#email-workers-size-limits)
* [Message size](#message-size)
* [Rules and addresses](#rules-and-addresses)
* [Email Routing summary for emails sent through Workers](#email-routing-summary-for-emails-sent-through-workers)
   
 

Was this helpful?
-----------------

   

[Edit](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/limits.mdx)  [Issue](https://github.com/cloudflare/cloudflare-docs/issues/new/choose)

1. [Products](/products/)
2. â¦
3. [Email Routing](/email-routing/)
4. [Limits](/email-routing/limits/)
    Page options

Limits
======

Email Workers size limits
-------------------------

When you process emails with Email Workers and you are on [Workersâ free pricing tier](/workers/platform/pricing/) you might encounter an allocation error. This may happen due to the size of the emails you are processing and/or the complexity of your Email Worker. Refer to [Worker limits](/workers/platform/limits/#worker-limits) for more information.

You can use the [log functionality for Workers](/workers/observability/logs/) to look for messages related to CPU limits (such as `EXCEEDED_CPU`) and troubleshoot any issues regarding allocation errors.

If you encounter these error messages frequently, consider upgrading to the [Workers Paid plan](/workers/platform/pricing/) for higher usage limits.

Message size
------------

Currently, Email Routing does not support messages bigger than 25 MiB.

Rules and addresses
-------------------

| Feature | Limit |
| --- | --- |
| [Rules](/email-routing/setup/email-routing-addresses/) | 200 |
| [Addresses](/email-routing/setup/email-routing-addresses/#destination-addresses) | 200 |

Need a higher limit?

To request an adjustment to a limit, complete the [Limit Increase Request Form â](https://forms.gle/ukpeZVLWLnKeixDu7). If the limit can be increased, Cloudflare will contact you with next steps.

Email Routing summary for emails sent through Workers
-----------------------------------------------------

Emails sent through Workers will show up in the Email Routing summary page as dropped even if they were successfully delivered.

Was this helpful?
-----------------

[Edit page](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/limits.mdx)

Last updated: Sep 29, 2024

[Previous   
 SPF records](/email-routing/troubleshooting/email-routing-spf-records/)   [Next   
 Postmaster](/email-routing/postmaster/)

* **Resources**
* [API](/api/)
* [New to Cloudflare?](/fundamentals/)
* [Products](/products/)
* [Sponsorships](/sponsorships/)
* [Open Source](https://github.com/cloudflare)

* **Support**
* [Help Center](https://support.cloudflare.com/)
* [System Status](https://www.cloudflarestatus.com/)
* [Compliance](https://www.cloudflare.com/trust-hub/compliance-resources/)
* [GDPR](https://www.cloudflare.com/trust-hub/gdpr/)

* **Company**
* [cloudflare.com](https://www.cloudflare.com/)
* [Our team](https://www.cloudflare.com/people/)
* [Careers](https://www.cloudflare.com/careers/)

* **Tools**
* [Cloudflare Radar](https://radar.cloudflare.com/)
* [Speed Test](https://speed.cloudflare.com/)
* [Is BGP Safe Yet?](https://isbgpsafeyet.com/)
* [RPKI Toolkit](https://rpki.cloudflare.com/)
* [Certificate Transparency](https://ct.cloudflare.com/)

* **Community**
* [X](https://x.com/cloudflare)
* [Discord](http://discord.cloudflare.com/)
* [YouTube](https://www.youtube.com/cloudflare)
* [GitHub](https://github.com/cloudflare/cloudflare-docs)

* 2025 Cloudflare, Inc.
* [Privacy Policy](https://www.cloudflare.com/privacypolicy/)
* [Terms of Use](https://www.cloudflare.com/website-terms/)
* [Report Security Issues](https://www.cloudflare.com/disclosure/)
* [Trademark](https://www.cloudflare.com/trademark/)
* ![privacy options](/_astro/privacyoptions.BU_YGpVA_22PXh4.svg) Cookie Settings

 

---

## https://developers.cloudflare.com/email-routing/postmaster/

    Postmaster Â· Cloudflare Email Routing docs






  [Skip to content](#_top)

[![](/_astro/logo.p_ySeMR1.svg)  Cloudflare Docs](/) 

Search

[Docs Directory](/products/)[APIs](https://developers.cloudflare.com/api/)[SDKs](/fundamentals/api/reference/sdks/)Help

 [Log in](https://dash.cloudflare.com/)   Select theme   DarkLightAuto

        

[**Email Routing**](/email-routing/)   

* [Overview](/email-routing/)
* Get started

   
  + [Overview](/email-routing/get-started/)
  + [Enable Email Routing](/email-routing/get-started/enable-email-routing/)
  + [Test Email Routing](/email-routing/get-started/test-email-routing/)
  + [Analytics](/email-routing/get-started/email-routing-analytics/)
  + [Audit logs](/email-routing/get-started/audit-logs/)
* Setup

   
  + [Overview](/email-routing/setup/)
  + [Configure rules and addresses](/email-routing/setup/email-routing-addresses/)
  + [DNS records](/email-routing/setup/email-routing-dns-records/)
  + [Disable Email Routing](/email-routing/setup/disable-email-routing/)
  + [Configure MTA-STS](/email-routing/setup/mta-sts/)
  + [Subdomains](/email-routing/setup/subdomains/)
* Email Workers

   
  + [Overview](/email-routing/email-workers/)
  + [Enable Email Workers](/email-routing/email-workers/enable-email-workers/)
  + [Edit Email Workers](/email-routing/email-workers/edit-email-workers/)
  + [Reply to emails from Workers](/email-routing/email-workers/reply-email-workers/)
  + [Send emails from Workers](/email-routing/email-workers/send-email-workers/)
  + [Runtime API](/email-routing/email-workers/runtime-api/)
  + [Local Development Beta](/email-routing/email-workers/local-development/)
  + [Demos](/email-routing/email-workers/demos/)
* Troubleshooting

   
  + [Overview](/email-routing/troubleshooting/)
  + [DNS records](/email-routing/troubleshooting/email-routing-dns-records/)
  + [SPF records](/email-routing/troubleshooting/email-routing-spf-records/)
* [Limits](/email-routing/limits/)
* [Postmaster](/email-routing/postmaster/)
* [API reference â API](/api/resources/email_routing/subresources/addresses/methods/list/)
* LLM resources

   
  + [llms.txt](/llms.txt)
  + [prompt.txt](/workers/prompt.txt)
  + [Email Routing llms-full.txt](/email-routing/llms-full.txt)
  + [Developer Platform llms-full.txt](/developer-platform/llms-full.txt)

 

[GitHub](https://github.com/cloudflare/cloudflare-docs)[X.com](https://x.com/cloudflare)[YouTube](https://www.youtube.com/cloudflare)

  Select theme   DarkLightAuto

On this page

* [Overview](#_top)
* [Postmaster](#postmaster) 
  + [Authenticated Received Chain (ARC)](#authenticated-received-chain-arc)
  + [Contact information](#contact-information)
  + [DKIM signature](#dkim-signature)
  + [DMARC enforcing](#dmarc-enforcing)
  + [IPv6 support](#ipv6-support)
  + [MX, SPF, and DKIM records](#mx-spf-and-dkim-records)
  + [Outbound prefixes](#outbound-prefixes)
  + [Outbound hostnames](#outbound-hostnames)
  + [Sender rewriting](#sender-rewriting)
  + [SMTP errors](#smtp-errors)
  + [Realtime Block Lists](#realtime-block-lists)
  + [Anti-spam](#anti-spam)
  + [SPF record](#spf-record)
* [Known limitations](#known-limitations) 
  + [Email address internationalization (EAI)](#email-address-internationalization-eai)
  + [Non-delivery reports (NDRs)](#non-delivery-reports-ndrs)
  + [Restrictive DMARC policies can make forwarded emails fail](#restrictive-dmarc-policies-can-make-forwarded-emails-fail)
  + [Sending or replying to an email from your Cloudflare domain](#sending-or-replying-to-an-email-from-your-cloudflare-domain)
  + [Signs such "+" and "." are treated as normal characters for custom addresses](#signs-such--and--are-treated-as-normal-characters-for-custom-addresses)

On this page
------------

* [Overview](#_top)
* [Postmaster](#postmaster) 
  + [Authenticated Received Chain (ARC)](#authenticated-received-chain-arc)
  + [Contact information](#contact-information)
  + [DKIM signature](#dkim-signature)
  + [DMARC enforcing](#dmarc-enforcing)
  + [IPv6 support](#ipv6-support)
  + [MX, SPF, and DKIM records](#mx-spf-and-dkim-records)
  + [Outbound prefixes](#outbound-prefixes)
  + [Outbound hostnames](#outbound-hostnames)
  + [Sender rewriting](#sender-rewriting)
  + [SMTP errors](#smtp-errors)
  + [Realtime Block Lists](#realtime-block-lists)
  + [Anti-spam](#anti-spam)
  + [SPF record](#spf-record)
* [Known limitations](#known-limitations) 
  + [Email address internationalization (EAI)](#email-address-internationalization-eai)
  + [Non-delivery reports (NDRs)](#non-delivery-reports-ndrs)
  + [Restrictive DMARC policies can make forwarded emails fail](#restrictive-dmarc-policies-can-make-forwarded-emails-fail)
  + [Sending or replying to an email from your Cloudflare domain](#sending-or-replying-to-an-email-from-your-cloudflare-domain)
  + [Signs such "+" and "." are treated as normal characters for custom addresses](#signs-such--and--are-treated-as-normal-characters-for-custom-addresses)
   
 

Was this helpful?
-----------------

   

[Edit](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/postmaster.mdx)  [Issue](https://github.com/cloudflare/cloudflare-docs/issues/new/choose)

1. [Products](/products/)
2. â¦
3. [Email Routing](/email-routing/)
4. [Postmaster](/email-routing/postmaster/)
    Page options

Postmaster
==========

This page provides technical information about Email Routing to professionals who administer email systems, and other email providers.

Here you will find information regarding Email Routing, along with best practices, rules, guidelines, troubleshooting tools, as well as known limitations for Email Routing.

Postmaster
----------

### Authenticated Received Chain (ARC)

Email Routing supports [Authenticated Received Chain (ARC) â](http://arc-spec.org/). ARC is an email authentication system designed to allow an intermediate email server (such as Email Routing) to preserve email authentication results. Google also supports ARC.

### Contact information

The best way to contact us is using our [community forum â](https://community.cloudflare.com/new-topic?category=Feedback/Previews%20%26%20Betas&tags=email) or our [Discord server â](https://discord.com/invite/cloudflaredev).

### DKIM signature

[DKIM (DomainKeys Identified Mail) â](https://en.wikipedia.org/wiki/DomainKeys_Identified_Mail) ensures that email messages are not altered in transit between the sender and the recipient's SMTP servers through public-key cryptography.

Through this standard, the sender publishes its public key to a domain's DNS once, and then signs the body of each message before it leaves the server. The recipient server reads the message, gets the domain public key from the domain's DNS, and validates the signature to ensure the message was not altered in transit.

Email Routing adds two new signatures to the emails in transit, one on behalf of the Cloudflare domain used for sender rewriting `email.cloudflare.net`, and another one on behalf of the customer's recipient domain.

Below is the DKIM key for `email.cloudflare.net`:

Terminal window

```


dig TXT cf2024-1._domainkey.email.cloudflare.net +short


```

```


"v=DKIM1; h=sha256; k=rsa; p=MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAiweykoi+o48IOGuP7GR3X0MOExCUDY/BCRHoWBnh3rChl7WhdyCxW3jgq1daEjPPqoi7sJvdg5hEQVsgVRQP4DcnQDVjGMbASQtrY4WmB1VebF+RPJB2ECPsEDTpeiI5ZyUAwJaVX7r6bznU67g7LvFq35yIo4sdlmtZGV+i0H4cpYH9+3JJ78k" "m4KXwaf9xUJCWF6nxeD+qG6Fyruw1Qlbds2r85U9dkNDVAS3gioCvELryh1TxKGiVTkg4wqHTyHfWsp7KD3WQHYJn0RyfJJu6YEmL77zonn7p2SRMvTMP3ZEXibnC9gz3nnhR6wcYL8Q7zXypKTMD58bTixDSJwIDAQAB"


```

You can find the DKIM key for the customer's `example.com` domain by querying the following:

Terminal window

```


dig TXT cf2024-1._domainkey.example.com +short


```

### DMARC enforcing

Email Routing enforces Domain-based Message Authentication, Reporting & Conformance (DMARC). Depending on the sender's DMARC policy, Email Routing will reject emails when there is an authentication failure. Refer to [dmarc.org â](https://dmarc.org/) for more information on this protocol.

### IPv6 support

Currently, Email Routing will connect to the upstream SMTP servers using IPv6 if they provide AAAA records for their MX servers, and fall back to IPv4 if that is not possible.

Below is an example of a popular provider that supports IPv6:

Terminal window

```


dig mx gmail.com


```

```


gmail.com. 3084 IN MX 5 gmail-smtp-in.l.google.com.



gmail.com. 3084 IN MX 20 alt2.gmail-smtp-in.l.google.com.



gmail.com. 3084 IN MX 40 alt4.gmail-smtp-in.l.google.com.



gmail.com. 3084 IN MX 10 alt1.gmail-smtp-in.l.google.com.



gmail.com. 3084 IN MX 30 alt3.gmail-smtp-in.l.google.com.


```

Terminal window

```


dig AAAA gmail-smtp-in.l.google.com


```

```


gmail-smtp-in.l.google.com. 17 IN AAAA 2a00:1450:400c:c09::1b


```

Email Routing also supports IPv6 through Cloudflareâs inbound MX servers.

### MX, SPF, and DKIM records

Email Routing automatically adds a few DNS records to the zone when our customers enable Email Routing. If we take `example.com` as an example:

```


example.com. 300 IN MX 13 amir.mx.cloudflare.net.



example.com. 300 IN MX 86 linda.mx.cloudflare.net.



example.com. 300 IN MX 24 isaac.mx.cloudflare.net.



example.com. 300 IN TXT "v=spf1 include:_spf.mx.cloudflare.net ~all"


```

[The MX (mail exchange) records â](https://www.cloudflare.com/learning/dns/dns-records/dns-mx-record/) tell the Internet where the inbound servers receiving email messages for the zone are. In this case, anyone who wants to send an email to `example.com` can use the `amir.mx.cloudflare.net`, `linda.mx.cloudflare.net`, or `isaac.mx.cloudflare.net` SMTP servers.

### Outbound prefixes

Email Routing sends its traffic using both IPv4 and IPv6 prefixes, when supported by the upstream SMTP server.

If you are a postmaster and are having trouble receiving Email Routing's emails, allow the following outbound IP addresses in your server configuration:

**IPv4**

`104.30.0.0/19`

**IPv6**

`2405:8100:c000::/38`

*Ranges last updated: December 13th, 2023*

### Outbound hostnames

In addition to the outbound prefixes, Email Routing will use the following outbound domains for the `HELO/EHLO` command:

* `cloudflare-email.net`
* `cloudflare-email.org`
* `cloudflare-email.com`

PTR records (reverse DNS) ensure that each hostname has an corresponding IP. For example:

Terminal window

```


dig a-h.cloudflare-email.net +short


```

```


104.30.0.7


```

Terminal window

```


dig -x 104.30.0.7 +short


```

```


a-h.cloudflare-email.net.


```

### Sender rewriting

Email Routing rewrites the SMTP envelope sender (`MAIL FROM`) to the forwarding domain to avoid issues with [SPF](#spf-record). Email Routing uses the [Sender Rewriting Scheme â](https://en.wikipedia.org/wiki/Sender_Rewriting_Scheme) to achieve this.

This has no effect to the end user's experience, though. The message headers will still report the original sender's `From:` address.

### SMTP errors

In most cases, Email Routing forwards the upstream SMTP errors back to the sender client in-session.

### Realtime Block Lists

Email Routing uses an internal Domain Name System Blocklists (DNSBL) service to check if the sender's IP is present in one or more Realtime Block Lists (RBL) lists. When the system detects an abusive IP, it blocks the email and returns an SMTP error:

```


554 <YOUR_IP_ADDRESS> found on one or more RBLs (abusixip). Refer to https://developers.cloudflare.com/email-routing/postmaster/#spam-and-abusive-traffic/


```

We update our RBLs regularly. You can use combined block list lookup services like [MxToolbox â](https://mxtoolbox.com/blacklists.aspx) to check if your IP matches other RBLs. IP reputation blocks are usually temporary, but if you feel your IP should be removed immediately, please contact the RBL's maintainer mentioned in the SMTP error directly.

### Anti-spam

In addition to DNSBL, Email Routing uses advanced heuristic and statistical analysis of the email's headers and text to calculate a spam score. We inject the score in the custom `X-Cf-Spamh-Score` header:

```


X-Cf-Spamh-Score: 2


```

This header is visible in the forwarded email. The higher the score, 5 being the maximum, the more likely the email is spam. Currently, this system is experimental and passive; we do not act on it and suggest that upstream servers and email clients don't act on it either.

We will update this page with more information as we fine-tune the system.

### SPF record

A SPF DNS record is an anti-spoofing mechanism that is used to specify which IP addresses and domains are allowed to send emails on behalf of your zone.

The Internet Engineering Task Force (IETF) tracks the SPFv1 specification [in RFC 7208 â](https://datatracker.ietf.org/doc/html/rfc7208). Refer to the [SPF Record Syntax â](http://www.open-spf.org/SPF_Record_Syntax/) to learn the SPF syntax.

Email Routing's SPF record contains the following:

```


v=spf1 include:_spf.mx.cloudflare.net ~all


```

In the example above:

* `spf1`: Refers to SPF version 1, the most common and more widely adopted version of SPF.
* `include`: Include a second query to `_spf.mx.cloudflare.net` and allow its contents.
* `~all`: Otherwise [`SoftFail` â](http://www.open-spf.org/SPF_Record_Syntax/) on all other origins. `SoftFail` means NOT allowed to send, but in transition. This instructs the upstream server to accept the email but mark it as suspicious if it came from any IP addresses outside of those defined in the SPF records.

If we do a TXT query to `_spf.mx.cloudflare.net`, we get:

```


_spf.mx.cloudflare.net. 300 IN TXT "v=spf1 ip4:104.30.0.0/20 ~all"


```

This response means:

* Allow all IPv4 IPs coming from the `104.30.0.0/20` subnet.
* Otherwise, `SoftFail`.

You can read more about SPF, DKIM, and DMARC in our [Tackling Email Spoofing and Phishing â](https://blog.cloudflare.com/tackling-email-spoofing/) blog.

---

Known limitations
-----------------

Below, you will find information regarding known limitations for Email Routing.

### Email address internationalization (EAI)

Email Routing does not support [internationalized email addresses â](https://en.wikipedia.org/wiki/International_email). Email Routing only supports [internationalized domain names â](https://en.wikipedia.org/wiki/Internationalized_domain_name).

This means that you can have email addresses with an internationalized domain, but not an internationalized local-part (the first part of your email address, before the `@` symbol). Refer to the following examples:

* `info@piÃ±ata.es` - Supported.
* `piÃ±ata@piÃ±ata.es` - Not supported.

### Non-delivery reports (NDRs)

Email Routing does not forward non-delivery reports to the original sender. This means the sender will not receive a notification indicating that the email did not reach the intended destination.

### Restrictive DMARC policies can make forwarded emails fail

Due to the nature of email forwarding, restrictive DMARC policies might make forwarded emails fail to be delivered. Refer to [dmarc.org â](https://dmarc.org/wiki/FAQ#My_users_often_forward_their_emails_to_another_mailbox.2C_how_do_I_keep_DMARC_valid.3F) for more information.

### Sending or replying to an email from your Cloudflare domain

Email Routing does not support sending or replying from your Cloudflare domain. When you reply to emails forwarded by Email Routing, the reply will be sent from your destination address (like `my-name@gmail.com`), not your custom address (like `info@my-company.com`).

### Signs such "`+`" and "`.`" are treated as normal characters for custom addresses

Email Routing does not have advanced routing options. Characters such as `+` or `.`, which perform special actions in email providers like Gmail and Outlook, are currently treated as normal characters on custom addresses. More flexible routing options are in our roadmap.

Was this helpful?
-----------------

[Edit page](https://github.com/cloudflare/cloudflare-docs/edit/production/src/content/docs/email-routing/postmaster.mdx)

Last updated: Mar 12, 2025

[Previous   
 Limits](/email-routing/limits/)   [Next   
 API reference â](/api/resources/email_routing/subresources/addresses/methods/list/)

* **Resources**
* [API](/api/)
* [New to Cloudflare?](/fundamentals/)
* [Products](/products/)
* [Sponsorships](/sponsorships/)
* [Open Source](https://github.com/cloudflare)

* **Support**
* [Help Center](https://support.cloudflare.com/)
* [System Status](https://www.cloudflarestatus.com/)
* [Compliance](https://www.cloudflare.com/trust-hub/compliance-resources/)
* [GDPR](https://www.cloudflare.com/trust-hub/gdpr/)

* **Company**
* [cloudflare.com](https://www.cloudflare.com/)
* [Our team](https://www.cloudflare.com/people/)
* [Careers](https://www.cloudflare.com/careers/)

* **Tools**
* [Cloudflare Radar](https://radar.cloudflare.com/)
* [Speed Test](https://speed.cloudflare.com/)
* [Is BGP Safe Yet?](https://isbgpsafeyet.com/)
* [RPKI Toolkit](https://rpki.cloudflare.com/)
* [Certificate Transparency](https://ct.cloudflare.com/)

* **Community**
* [X](https://x.com/cloudflare)
* [Discord](http://discord.cloudflare.com/)
* [YouTube](https://www.youtube.com/cloudflare)
* [GitHub](https://github.com/cloudflare/cloudflare-docs)

* 2025 Cloudflare, Inc.
* [Privacy Policy](https://www.cloudflare.com/privacypolicy/)
* [Terms of Use](https://www.cloudflare.com/website-terms/)
* [Report Security Issues](https://www.cloudflare.com/disclosure/)
* [Trademark](https://www.cloudflare.com/trademark/)
* ![privacy options](/_astro/privacyoptions.BU_YGpVA_22PXh4.svg) Cookie Settings

 

---

