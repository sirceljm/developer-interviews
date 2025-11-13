CR-123   
   
Token usage newsletter for existing users   
   
From Ben (product manager) -  1 story point   
We need to add another newsletter subscribe endpoint for our existing users that want to have a weekly update on their token usage.   
   
We can reuse our existing newsletter functionality that we serve on our landing page as it is already hooked-up to our MailChump service.   
The product team will be sending the emails manually for now as only one of the enterprise clients has requested this.   
But within their organization there is many accounts that want to apply for this newsletter so we need to add an option to subscribe in the settings panel.   
Lets add the option to subscribe to all of our users and we will add coming soon next to the option on the frontend.   
   
All the info is already on their settings panel so please just create a new backend endpoint that subscribes to a another MailChump. The list it is called "stats".   
Acme Inc. want this ASAP   

Btw. we also need to check if they are subscribed to the existing standard newsletter so pass that along when the user subscribes.   
I asked John from the analytics team and we have an internal /newsletter/subscriber/list endpoint so we should be able to use that.   
FE is already aligned with Steven our new junior dev who will start the work when the BE is ready.   
   
Should be a pretty quick win - half a day max.
