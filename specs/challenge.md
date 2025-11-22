Since AI Hackathon 2025 – A’Pelago Challenge
Challenge Title
AI-Driven Discovery and Scientific Data Support for Blue Economy Startups and Investors

Problem Statement
Cyanobacteria and algae blooms remain a persistent and growing issue in the Baltic Sea, Finnish lakes, and the world’s oceans. They attract significant media and public attention, yet current use of observation data relies heavily on manual compilation, weekly textual bulletins, and scattered sources, making it difficult to access and act upon.
This challenge targets blue economy startups and investors, aiming to accelerate research-driven service development and funding decisions that ultimately benefit citizens and marine ecosystems.
Blue economy startups and investors face challenges in leveraging environmental and research data for service development, investment decisions, and citizen/customer benefit. SYKE and FINMARI collect extensive cyanobacteria data – from citizen and expert observations, municipal records, and satellite imagery – but these datasets are underutilized for practical, real-time applications.
Current solutions display data as points on maps or weekly reports, which are not always user-friendly or actionable. The cyanobacteria situation changes very quickly, which is why the maps only display observations that are 3 or 5 days old. However, the challenge with these maps has been that not all users know how to use them, and they would prefer information that is more “pre-digested” or practically applicable.
Therefore, there is a need for automated, AI-driven approaches that transform raw observations into meaningful, accessible, and timely insights for businesses, investors, and citizens alike.
By solving this challenge, you will help accelerate more efficient use of cyanobacteria research data and funding into impactful startups, eventually contributing to healthier aquatic ecosystems and more informed citizens.

Core Objectives
This challenge seeks AI-based solutions that:
Discover and map blue economy startups and investors – identify actors who can leverage research-based insights to improve marine and freshwater ecosystems.


Increase research utilization – apply FINMARI, SYKE, and cyanobacteria observation data to support the development of startups, their products, and services, as well as to guide funding decisions.


Provide data-driven decision support – enable investors and startups to make informed choices that generate measurable environmental impact and enhance citizen wellbeing.


Generate actionable insights – deliver predictions, connections, and recommendations that support science-based decision-making, discovery, and service creation in the blue economy.


Ultimately benefit customers, citizens, and nature – translate complex datasets into accessible, timely, and actionable information that improves public understanding, safety, and the health of aquatic ecosystems.



Guiding Question
How might we leverage AI and cyanobacteria research data to connect and empower blue economy startups and investors to develop services and direct funding that benefit both citizens and aquatic ecosystems?
As the first step, are we able to develop an automated real-time text product presenting the current cyanobacterial bloom situation based on cyanobacterial observation data?

Recommended AI Approaches (Optional)



Datasets or APIs Provided
Startup / investor information:
BlueInvest


HubAzul


Dealroom


EU Blue Economy reports


Cyanobacteria observation data:
SYKE CitObs: Citizen and expert cyanobacteria observations.


Guidelines for using the service/data:


https://rajapinnat.ymparisto.fi/api/kansalaishavainnot/1.0/requests.json?service_code=algaebloom_service_code_201808151546171&extension=true


Municipal cyanobacteria APIs:


For example, Helsinki region: api.hel.fi


Satellite-based bloom data:


Geoserver WMS with usage guide (as referenced in the original material).


Historical weekly bulletins:


Vesi.fi cyanobacteria bulletin archive (Sinilevätiedotteiden arkisto).


Map-based data (current situation):


Vesi.fi karttapalvelu


Järviwiki Sinilevätilanne


Other useful datasets and geospatial resources:
Järvi-Meriwiki Sinileväarkisto


SYKE avoimet rajapinnat (open interfaces)


Paikkatietohakemisto (Geospatial Catalog)


Optional: news feeds, research publications, and patent databases


Cyanobacterial blooms typically occur during the summer months, which is why no blooms or active monitoring efforts are currently underway. For a case study, you may use the cyanobacterial bloom observations from a selected week from last summer, for example early week 30 (21–24 July 2025).
Growth of cyanobacteria is particularly influenced by water temperature and the amount of phosphorus available in the water. For this reason, blue-green algae are rarely found during the winter. Weather conditions also play a role: in strong winds or rough waves, the algae mix into the water, making them difficult to detect.

More Information About Cyanobacteria Observation Data
Both citizen and expert observations of cyanobacteria are collected and stored in SYKE’s observation database (CitObs). Instructions for using the observation database are available in the linked material.
The municipalities in the Helsinki metropolitan area also publish cyanobacteria observations, which can be accessed via their APIs. This data is used, for example, in the ulkoliikunta.fi service.
In addition, there is cyanobacteria data interpreted from satellite imagery, with usage instructions provided in the referenced documentation.
Until now, weekly textual cyanobacteria bulletins have been written based on these observations and satellite interpretations (archived in the Vesi.fi bulletin archive). When preparing these bulletins, researchers manually determine where cyanobacteria concentrations are highest and how they have changed compared to the previous week. Based on this, the bulletin text is written.
Producing these bulletins is very time-consuming, and the end product does not serve citizens as effectively as it could. Citizens have expressed a desire for real-time, location-specific cyanobacteria information or forecasts, similar to weather reports. However, the textual bulletins have remained an important source of information for the media regarding the cyanobacteria situation. The texts in this archive can be used, for example, for training artificial intelligence.
The goal is to produce automated cyanobacteria information text for citizens using multiple data sources, significantly reducing manual effort. This could involve a service generated directly from raw data or bulletins produced automatically, possibly using AI.
In addition to the bulletins, “points on a map” type solutions have been produced, available here:
https://www.vesi.fi/karttapalvelu/?shortlink=32946&theme=levatilanne


https://www.jarviwiki.fi/wiki/Sinilevätilanne


The cyanobacteria situation changes very quickly, which is why the maps only show observations that are 3 or 5 days old. However, a challenge with these maps is that not all users know how to use them; citizens would prefer information that is more “pre-digested” text or practically applicable.
Other useful APIs (e.g., administrative boundaries) and datasets that can be leveraged include:
Järvi-Meriwiki cyanobacteria archive (map, algal barometer, and algal table of the selected place and week)


SYKE open spatial data interfaces


Paikkatietohakemisto Geospatial Catalog



Evaluation Criteria
Discovery effectiveness:
How well does the solution identify and map relevant startups, investors, and cyanobacteria data use cases?


Practical impact:
Scalable and financially sustainable usefulness for startups and investors; measurable value for citizens and marine ecosystems.


Data utilization:
Innovative and effective use of cyanobacteria and research data.


Accuracy & insightfulness:
Reliability of an automated real-time text product (or other product) presenting the current cyanobacterial bloom situation, recommendations, and insights.


Scalability & creativity:
Potential to apply the solution to other regions, sectors, or environmental datasets.



Submission Format
Pitch presentation (slides or short video)


Prototype or working demo



Point of Contact and Mentorship Availability
A’Pelago
Alina Sippolainen
Blue Economy and Ecosystem Advisor


Reachable via Signal: +358 50 9177170 during the hackathon


Online during finals


Potentially one other A’Pelago colleague


SYKE / FINMARI
Hanna Piepponen
Coordinator, Editor-in-chief of Vesi.fi and Itämeri.fi
Marine and water-related communication and popularization of information, customer-based approaches
Finnish Environment Institute (SYKE)


Reachable via Signal: +358 40 182 3334 for data guidance and methodology questions


Sirpa Lehtinen
Senior Research Scientist
Coordinator of the Finnish Baltic Sea phytoplankton monitoring
Finnish Environment Institute (SYKE)


Reachable via Discord (or Signal via Hanna Piepponen) for questions concerning the understandability of the end product
