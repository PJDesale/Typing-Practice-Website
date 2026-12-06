USE typing_analytics_db;
-- English passages only. Safe to run more than once: a passage is added only if its title is not already present.
INSERT INTO passages(title,content,language,difficulty,source)
SELECT t,c,'English',d,'system' FROM (
 SELECT 'The Power of Practice' t,'Small steps taken every day can create meaningful progress. Practice helps us build confidence, improve our skills, and learn from mistakes. Focus on steady improvement rather than perfection.' c,'Beginner' d
 UNION ALL SELECT 'A Walk in the Morning','A quiet walk in the morning clears the mind and gives energy for the day. The air is fresh, the streets are calm, and every step feels like a small fresh start.','Beginner'
 UNION ALL SELECT 'Reading Every Day','Reading a few pages each day builds vocabulary and focus. Books let us travel to new places, meet new people, and see the world through different eyes.','Beginner'
 UNION ALL SELECT 'Technology in Education','Technology has changed the way students discover information and collaborate. Digital tools can make learning more flexible, but curiosity, discipline, and critical thinking remain essential.','Intermediate'
 UNION ALL SELECT 'Teamwork at Work','Good teams share goals, listen carefully, and respect different ideas. When people trust each other, difficult problems become easier to solve and success is shared by everyone.','Intermediate'
 UNION ALL SELECT 'Healthy Habits','Regular sleep, balanced meals, and light exercise improve both concentration and mood. Small healthy habits, repeated daily, matter far more than occasional big efforts.','Intermediate'
 UNION ALL SELECT 'Data and Better Decisions','Data analytics transforms raw information into useful insights. By cleaning data, exploring patterns, and communicating findings through clear visualizations, analysts help organizations make informed decisions.','Advanced'
 UNION ALL SELECT 'Sustainable Cities','Urban planners increasingly prioritize public transportation, renewable energy, and green spaces. Sustainable development requires balancing economic growth, environmental protection, and the well-being of every resident.','Advanced'
) x WHERE NOT EXISTS (SELECT 1 FROM passages p WHERE p.title=x.t);
