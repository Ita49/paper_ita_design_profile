import {defineField, defineType} from 'sanity'

export default defineType({
  name: 'videoEmbed',
  title: 'YouTube Video',
  type: 'object',
  description: 'Embeds a YouTube video in the post. Paste the normal YouTube link (watch, youtu.be or shorts).',
  fields: [
    defineField({
      name: 'url',
      title: 'YouTube URL',
      type: 'url',
      validation: (Rule) =>
        Rule.required().uri({scheme: ['https']}).custom((value) => {
          if (!value) return true
          return /(youtube\.com|youtu\.be)/.test(value) ? true : 'Please paste a YouTube link'
        }),
    }),
    defineField({
      name: 'caption',
      title: 'Caption (optional)',
      type: 'string',
    }),
  ],
  preview: {
    select: {url: 'url', caption: 'caption'},
    prepare({url, caption}) {
      return {title: caption || 'YouTube video', subtitle: url}
    },
  },
})
